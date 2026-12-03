javascript
#!/usr/bin/env node
/**
 * =============================================================================
 * SCRIPT        : deploy_ethos_permaweb.js (ETHOS ANS-104 Permaweb Deployer)
 * SUBSTRATE     : Arweave v2.9+ (ANS-104 Data Items) • Turbo SDK • AR.IO / ArNS
 * TARGETS       : genesis.ethos • ethosdepot.com • 0xCOMMONS Repository
 * CONSTRAINTS   : Enforces <= 64 KB EBNF Container Ceiling & Section 4.7 Tags
 * GENESIS       : Charles Fox (ETHOS-FOUNDER / 0x00-GENESIS-FOX)
 * =============================================================================
 *
 * Installation:
 *   npm install @ardrive/turbo-sdk arweave
 *
 * Usage:
 *   ARWEAVE_JWK_PATH=./genesis_wallet.json node deploy_ethos_permaweb.js ../web-portal
 */

import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { TurboFactory } from "@ardrive/turbo-sdk";

// -----------------------------------------------------------------------------
// 1. ETHOS HARDCODED DEPLOYMENT INVARIANTS
// -----------------------------------------------------------------------------
const GENESIS_CREATOR = "0x00-GENESIS-FOX";
const GENESIS_NAME = "Charles Fox";
const MAX_EBNF_CONTAINER_BYTES = 65536; // Strict 64 KB stack limit
const PARITY_PEG = "£0.01 = 1 $ETHOS";
const APP_NAME = "ETHOS-IVM-2026";
const APP_VERSION = "1.1.0";

const CONTENT_TYPES = {
  ".html": "text/html",
  ".json": "application/json",
  ".md": "text/markdown",
  ".txt": "text/plain",
  ".ebnf": "application/ebnf+ethos",
  ".lua": "text/x-lua",
  ".erl": "text/x-erlang",
  ".xml": "application/xml",
  ".js": "application/javascript",
  ".css": "text/css"
};

// Silicon-layer pre-pinning checks (0xHUMAN-PRIME & TASK-26)
const FORBIDDEN_PATTERNS = [
  /freeze_wallet/i,
  /block_travel/i,
  /ai_executive/i,
  /national_id\s*:/i,
  /passport\s*:/i,
  /dob\s*:/i,
  /citizen_name\s*:/i,
  /iban\s*:/i
];

// -----------------------------------------------------------------------------
// 2. PRE-UPLOAD SILICON INVARIANT AUDIT
// -----------------------------------------------------------------------------
function auditFileBeforePin(filePath, buffer) {
  const ext = path.extname(filePath).toLowerCase();
  const baseName = path.basename(filePath);
  const byteSize = buffer.length;
  const sha256 = crypto.createHash("sha256").update(buffer).digest("hex");

  // Enforce strict 64 KB limit on EBNF containers (Pointer-vs-Payload Rule)
  if (ext === ".ebnf" && byteSize > MAX_EBNF_CONTAINER_BYTES) {
    throw new Error(
      `[GATE_2_HALT] ${baseName} is ${byteSize} bytes (exceeds ${MAX_EBNF_CONTAINER_BYTES}-byte 64 KB ceiling).`
    );
  }

  // Audit text-based EBNF containers for 0xHUMAN-PRIME, Zero-PII & Sec 4.7
  if (ext === ".ebnf") {
    const text = buffer.toString("utf8");
    if (!text.includes(GENESIS_CREATOR)) {
      throw new Error(
        `[GATE_5_REJECT] ${baseName} missing Section 4.7 attribution (${GENESIS_CREATOR}).`
      );
    }
    for (const rx of FORBIDDEN_PATTERNS) {
      if (rx.test(text)) {
        throw new Error(
          `[GATE_3_4_HALT (!)] ${baseName} failed 0xHUMAN-PRIME or TASK-26 PII scan (${rx}).`
        );
      }
    }
  }

  return {
    baseName,
    ext,
    byteSize,
    sha256,
    contentType: CONTENT_TYPES[ext] || "application/octet-stream"
  };
}

// -----------------------------------------------------------------------------
// 3. RECURSIVE DIRECTORY SCANNER & ANS-104 BUNDLE UPLOADER
// -----------------------------------------------------------------------------
function collectFiles(dirPath) {
  const results = [];
  for (const entry of fs.readdirSync(dirPath, { withFileTypes: true })) {
    const fullPath = path.join(dirPath, entry.name);
    if (entry.isDirectory()) {
      results.push(...collectFiles(fullPath));
    } else if (entry.isFile()) {
      results.push(fullPath);
    }
  }
  return results;
}

async function deployEthosPermaweb() {
  const targetDir = process.argv[2] || "./dist";
  const jwkPath = process.env.ARWEAVE_JWK_PATH || "./genesis_wallet.json";

  if (!fs.existsSync(targetDir)) {
    console.error(`Error: Target directory '${targetDir}' not found.`);
    process.exit(1);
  }
  if (!fs.existsSync(jwkPath)) {
    console.error(
      `Error: Arweave JWK wallet not found at '${jwkPath}'. Set ARWEAVE_JWK_PATH.`
    );
    process.exit(1);
  }

  const jwk = JSON.parse(fs.readFileSync(jwkPath, "utf8"));
  const turbo = TurboFactory.authenticated({ privateKey: jwk });

  const files = collectFiles(targetDir);
  if (files.length === 0) {
    console.error(`Error: No files found inside '${targetDir}'.`);
    process.exit(1);
  }

  console.log(`=== ETHOS ANS-104 PERMAWEB DEPLOYMENT (${APP_NAME} v${APP_VERSION}) ===`);
  console.log(`Genesis Creator : ${GENESIS_NAME} (${GENESIS_CREATOR})`);
  console.log(`Parity Anchor   : ${PARITY_PEG}`);
  console.log(`Files Queued    : ${files.length}\n`);

  const manifestPaths = {};
  const receiptLog = [];

  for (const filePath of files) {
    const buffer = fs.readFileSync(filePath);
    const audit = auditFileBeforePin(filePath, buffer);
    const relPath = path.relative(targetDir, filePath).split(path.sep).join("/");

    // Deterministic GraphQL Tags indexed by ETHOS-SEARCH (EBNF-SEARCH-2932)
    const tags = [
      { name: "Content-Type", value: audit.contentType },
      { name: "App-Name", value: APP_NAME },
      { name: "App-Version", value: APP_VERSION },
      { name: "Creator", value: GENESIS_CREATOR },
      { name: "Creator-Name", value: GENESIS_NAME },
      { name: "Section-4-7-Attribution", value: "IMMUTABLE_GENESIS_LOCK" },
      { name: "Parity-Peg", value: PARITY_PEG },
      { name: "Container-Bytes", value: String(audit.byteSize) },
      { name: "Payload-SHA256", value: audit.sha256 },
      { name: "Logical-Path", value: relPath }
    ];

    const uploadResult = await turbo.uploadFile({
      fileStreamFactory: () => fs.createReadStream(filePath),
      fileSizeFactory: () => audit.byteSize,
      dataItemOpts: { tags }
    });

    const txId = uploadResult.id;
    manifestPaths[relPath] = { id: txId };
    receiptLog.push({
      path: relPath,
      txId,
      bytes: audit.byteSize,
      sha256: audit.sha256
    });

    console.log(
      `[PINNED] ${relPath} -> ar://${txId} (${audit.byteSize.toLocaleString()} B)`
    );
  }

  // ---------------------------------------------------------------------------
  // 4. GENERATE & PIN ARWEAVE PATH MANIFEST (FOR genesis.ethos & ethosdepot.com)
  // ---------------------------------------------------------------------------
  const arweaveManifest = {
    manifest: "arweave/paths",
    version: "0.2.0",
    index: {
      path: manifestPaths["index.html"] ? "index.html" : Object.keys(manifestPaths)[0]
    },
    paths: manifestPaths
  };

  const manifestBuffer = Buffer.from(JSON.stringify(arweaveManifest, null, 2), "utf8");
  const manifestSha256 = crypto
    .createHash("sha256")
    .update(manifestBuffer)
    .digest("hex");

  const manifestUpload = await turbo.uploadFile({
    fileStreamFactory: () => fs.createReadStream(writeTempManifest(manifestBuffer)),
    fileSizeFactory: () => manifestBuffer.length,
    dataItemOpts: {
      tags: [
        { name: "Content-Type", value: "application/x.arweave-manifest+json" },
        { name: "App-Name", value: APP_NAME },
        { name: "App-Version", value: APP_VERSION },
        { name: "Creator", value: GENESIS_CREATOR },
        { name: "Section-4-7-Attribution", value: "IMMUTABLE_GENESIS_LOCK" },
        { name: "Namespace", value: "genesis.ethos" },
        { name: "Web2-Bridge-Domain", value: "ethosdepot.com" },
        { name: "Manifest-SHA256", value: manifestSha256 }
      ]
    }
  });

  const deploymentSummary = {
    deployed_at_utc: new Date().toISOString(),
    genesis_creator: GENESIS_CREATOR,
    parity_peg: PARITY_PEG,
    root_manifest_tx: manifestUpload.id,
    gateway_url: `https://arweave.net{manifestUpload.id}`,
    arns_target: "genesis.ethos",
    dns_target: "ethosdepot.com",
    pinned_files: receiptLog
  };

  fs.writeFileSync(
    "./ethos_permaweb_deployment_receipt.json",
    JSON.stringify(deploymentSummary, null, 2),
    "utf8"
  );

  console.log("\n=== PERMAWEB MANIFEST PINNED SUCCESSFULLY ===");
  console.log(`Root Manifest TX : ar://${manifestUpload.id}`);
  console.log(`Live Gateway URL : https://arweave.net{manifestUpload.id}`);
  console.log(`ArNS / DNS Target: genesis.ethos -> ethosdepot.com`);
  console.log(`Audit Receipt    : ./ethos_permaweb_deployment_receipt.json`);
}

function writeTempManifest(buf) {
  const tmpPath = path.join(osTmpDir(), `ethos_manifest_${Date.now()}.json`);
  fs.writeFileSync(tmpPath, buf);
  return tmpPath;
}

function osTmpDir() {
  return process.env.TMPDIR || process.env.TEMP || "/tmp";
}

deployEthosPermaweb().catch((err) => {
  console.error("\n[DEPLOYMENT ABORTED]", err.message);
  process.exit(1);
});
