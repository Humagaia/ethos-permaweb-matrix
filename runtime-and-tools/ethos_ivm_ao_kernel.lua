lua
-- =============================================================================
-- MODULE        : ETHOS-IVM-2026 AO Mainnet Reference Kernel (v1.1.0)
-- SUBSTRATE     : AO Mainnet Sandboxed WASM Process & Arweave v2.9+ (ANS-104)
-- SYNTAX        : ETHOS Primitive Syntax Standard v1.0.0 ([...] <...> ! ^ v)
-- CONSTRAINTS   : <= 65,536 Bytes (64 KB) | Non-Recursive AST | Zero-PII
-- GENESIS       : Charles Fox (ETHOS-FOUNDER / 0x00-GENESIS-FOX) — Sec. 4.7
-- =============================================================================

local json = require("json")
local crypto = require(".crypto")

-- -----------------------------------------------------------------------------
-- 1. IMMUTABLE GENESIS & SILICON-LAYER INVARIANTS (LOCKED AT COMPILATION)
-- -----------------------------------------------------------------------------
GENESIS_CREATOR   = "0x00-GENESIS-FOX"
MAX_STACK_BYTES   = 65536                 -- Strict 64 KB container ceiling
PARITY_GBP_PENCE  = 1                     -- £0.01 = 1 $ETHOS (100 $ETHOS = £1.00)
ATOMIC_DECIMALS   = 100000000             -- 10^-8 atomic micro-units per $ETHOS
MAX_SUPPLY_ETHOS  = 1000000000            -- 1,000,000,000 (1B) hard supply cap
MAX_SUPPLY_ATOMIC = MAX_SUPPLY_ETHOS * ATOMIC_DECIMALS
UPTIME_FLOOR_BPS  = 9998                  -- 99.98% mandatory node health floor

-- Genesis 4-Pool Allocation (in atomic micro-units)
State = State or {
  GenesisCompiled   = false,
  FounderVetoActive = true,               -- Permanently self-deletes at Phase II
  NodeHealthBps     = 10000,
  TotalMintedAtomic = MAX_SUPPLY_ATOMIC,
  Vaults = {
    PUBLIC_COMMONS        = 400000000 * ATOMIC_DECIMALS, -- 40%
    FOUNDER_ONBOARDING    = 100000000 * ATOMIC_DECIMALS, -- 10% (100M unlocked)
    FOUNDER_FAMILY_LOCKED = 200000000 * ATOMIC_DECIMALS, -- 20% (200M vested)
    ECOSYSTEM_INCENTIVES  = 200000000 * ATOMIC_DECIMALS, -- 20%
    AMM_INSULATION_BUFFER = 100000000 * ATOMIC_DECIMALS, -- 10%
    DISENFRANCHISE_FUND   = 0,
    HUMAGAIA_FUND         = 0,
    SOVEREIGN_STATE_VAULT = 0,
    ARWEAVE_ENDOWMENT     = 0
  },
  Balances         = {},  -- [Anchor_ID] = atomic_micro_units
  Anchors          = {},  -- [Anchor_ID] = { enclave_pub, task26_hash, referrer, created_at }
  Task26Index      = {},  -- [task26_nullifier_hash] = Anchor_ID (Global deduplication)
  ScriptRegistry   = {},  -- [Script_Hash] = { creator, facilitator, module_id, tx_id }
  Blacklist        = {},  -- [Anchor_ID] = reason (0xCLEANSE sanctions)
  FifoClaims       = {}   -- Chronological queue for retroactive grants & fiat clearing
}

-- Forbidden coercive / PII / supply-violation patterns (0xHUMAN-PRIME & TASK-26)
local COERCION_PATTERNS = {
  "freeze_wallet", "block_travel", "ai_executive", "behavioral_steering",
  "predictive_pacing", "synthetic_dispersant", "mint_above_cap"
}

local RAW_PII_PATTERNS = {
  "national_id%s*:", "passport%s*:", "dob%s*:", "citizen_name%s*:",
  "iban%s*:", "medical_record%s*:", "raw_voice_audio"
}

-- -----------------------------------------------------------------------------
-- 2. NON-RECURSIVE EBNF PARSER & 6-GATE SILICON VALIDATOR
-- -----------------------------------------------------------------------------
local function parse_and_validate_ebnf(raw_script)
  if type(raw_script) ~= "string" or #raw_script == 0 then
    return nil, "GATE_1_ERROR: Empty EBNF container."
  end

  -- Gate 2: Bounded 64 KB Stack Ceiling
  local byte_size = #raw_script
  if byte_size > MAX_STACK_BYTES then
    return nil, string.format(
      "GATE_2_ERROR: Stack ceiling exceeded (%d / %d bytes).",
      byte_size, MAX_STACK_BYTES
    )
  end

  local lower_script = string.lower(raw_script)

  -- Gate 3: ETHOS-HUMAN-PRIME Anti-Coercion Bitmask
  for _, pat in ipairs(COERCION_PATTERNS) do
    if string.find(lower_script, pat) then
      return nil, "GATE_3_HALT (!): 0xHUMAN-PRIME bitmask triggered on token: " .. pat
    end
  end

  -- Gate 4: Zero-PII & TASK-26 Enforcement
  for _, pat in ipairs(RAW_PII_PATTERNS) do
    if string.find(lower_script, pat) then
      return nil, "GATE_4_REJECT (!): Plaintext PII field detected (" .. pat .. "). Hash via TASK-26 off-chain."
    end
  end

  -- Gate 5: Section 4.7 Genesis Creator Attribution
  if not string.find(raw_script, GENESIS_CREATOR, 1, true) then
    return nil, "GATE_5_REJECT: Missing Section 4.7 genesis attribution (" .. GENESIS_CREATOR .. ")."
  end

  -- Gate 1: Non-Recursive AST Check (LHS rule identifier cannot appear in RHS)
  local lhs = raw_script:match("^%s*([A-Za-z0-9_]+)%s*=")
  if lhs then
    local eq_pos = raw_script:find("=", 1, true)
    local rhs = raw_script:sub(eq_pos + 1)
    if rhs:find("%f[%w_]" .. lhs .. "%f[^%w_]") then
      return nil, "GATE_1_HALT (!): Recursive production call forbidden in EBNF-IVM-2026 (" .. lhs .. ")."
    end
  end

  -- Extract ordered [...] Shell Containers, <...> Vector Ports, and Modifiers
  local tokens = {}
  for shell in raw_script:gmatch("%[(.-)%]") do
    table.insert(tokens, { type = "SHELL", value = shell })
  end

  local ports = {}
  for port in raw_script:gmatch("<%s*[\"']?(.-)[\"']?%s*>") do
    if port == "->" or port == "<-" or port == "=>" then
      table.insert(ports, port)
    else
      return nil, "GATE_1_ERROR: Invalid VectorPort '" .. port .. "'. Must be ->, <-, or =>."
    end
  end

  if #tokens == 0 or #ports == 0 then
    return nil, "GATE_1_ERROR: Container requires at least one [...] Shell and one <...> VectorPort."
  end

  local modifier = nil
  if raw_script:find("%s!%s*;") or raw_script:find("%]%s*!") then modifier = "!"
  elseif raw_script:find("%s%^%s*;") or raw_script:find("%]%s*%^") then modifier = "^"
  elseif raw_script:find("%sv%s*;") or raw_script:find("%]%s*v") then modifier = "v"
  end

  return {
    bytes    = byte_size,
    shells   = tokens,
    ports    = ports,
    modifier = modifier,
    sha256   = crypto.digest.sha256(raw_script).asHex()
  }, nil
end

-- -----------------------------------------------------------------------------
-- 3. CORE AO HANDLERS (GENESIS, ONBOARDING, TRANSFERS, CONCILIUM & DRYRUN)
-- -----------------------------------------------------------------------------

-- Phase II Genesis Compilation & Self-Termination of Founder Veto (Sec. 19.2)
Handlers.add("GenesisCompile", Handlers.utils.hasMatchingTag("Action", "Genesis-Compile"), function(msg)
  assert(not State.GenesisCompiled, "Genesis already compiled and locked.")
  assert(msg.From == GENESIS_CREATOR or msg.Tags["Genesis-Anchor"] == GENESIS_CREATOR, "Unauthorized genesis caller.")

  State.Anchors[GENESIS_CREATOR] = {
    enclave_pub = msg.Tags["Enclave-PubKey"] or "0xGENESIS_ENCLAVE_ROOT",
    task26_hash = msg.Tags["Task26-Hash"] or "0xGENESIS_TASK26_ROOT",
    referrer    = GENESIS_CREATOR,
    created_at  = msg.Timestamp
  }
  State.Balances[GENESIS_CREATOR] = 0

  -- Self-delete Founder Veto authority permanently
  State.FounderVetoActive = false
  State.GenesisCompiled   = true

  ao.send({
    Target = msg.From,
    Action = "Genesis-Compiled-Success",
    Data   = json.encode({
      status             = "PURE_CODE_HEGEMONY_ACTIVE",
      founder_veto       = State.FounderVetoActive,
      supply_cap_ethos   = MAX_SUPPLY_ETHOS,
      parity             = "£0.01 = 1 $ETHOS",
      concilium_active   = true
    })
  })
end)

-- EBNF-ERASER-2930 & TASK-26 Zero-Freeze Onboarding / Reconciliation (Sec. 7.3–7.5)
Handlers.add("OnboardAnchor", Handlers.utils.hasMatchingTag("Action", "Onboard-Anchor"), function(msg)
  local task26_hash  = assert(msg.Tags["Task26-Hash"], "Missing TASK-26 Argon2id+OPRF+SHA256 hash.")
  local new_anchor   = assert(msg.Tags["Anchor-ID"], "Missing Anchor-ID.")
  local enclave_pub  = assert(msg.Tags["Enclave-PubKey"], "Missing Tier A/B hardware enclave key.")
  local referrer     = msg.Tags["Referrer-Key"]

  -- Orphan Routing Override Protocol (Section 7.5)
  if not referrer or referrer == "" or not State.Anchors[referrer] then
    referrer = GENESIS_CREATOR
  end

  -- Zero-Freeze Account Reconciliation Loop (Section 7.4)
  local existing_anchor = State.Task26Index[task26_hash]
  if existing_anchor then
    State.Anchors[existing_anchor].enclave_pub = enclave_pub
    ao.send({
      Target = msg.From,
      Action = "Identity-Reconciled",
      Data   = json.encode({
        status          = "RECONCILED_ZERO_FREEZE",
        restored_anchor = existing_anchor,
        balance_ethos   = (State.Balances[existing_anchor] or 0) / ATOMIC_DECIMALS
      })
    })
    return
  end

  -- Mint 100 $ETHOS welcome allocation from Onboarding Vault (£1.00 = 100 $ETHOS)
  local welcome_atomic = 100 * ATOMIC_DECIMALS
  assert(State.Vaults.FOUNDER_ONBOARDING >= welcome_atomic, "Onboarding Vault depleted; awaiting parity refill.")

  State.Vaults.FOUNDER_ONBOARDING = State.Vaults.FOUNDER_ONBOARDING - welcome_atomic
  State.Task26Index[task26_hash]  = new_anchor
  State.Anchors[new_anchor]       = {
    enclave_pub = enclave_pub,
    task26_hash = task26_hash,
    referrer    = referrer,
    created_at  = msg.Timestamp
  }
  State.Balances[new_anchor]      = welcome_atomic

  ao.send({
    Target = msg.From,
    Action = "Activation-Complete",
    Data   = json.encode({
      proclamation = "Activation complete. 100 $ETHOS utility tokens have been pinned to your unique anchor.",
      anchor       = new_anchor,
      lineage      = string.format("[%s] -> <Ingress_Port> -> [%s]", referrer, new_anchor),
      balance      = 100
    })
  })
end)

-- ETHOS-ASSET-FLOW Zero-Slippage Conveyor Transfer + 60/40 Sampling Split (Module 30)
Handlers.add("AssetFlow", Handlers.utils.hasMatchingTag("Action", "Asset-Flow"), function(msg)
  local sender    = assert(msg.Tags["Sender-Anchor"], "Missing Sender-Anchor.")
  local recipient = assert(msg.Tags["Recipient-Anchor"], "Missing Recipient-Anchor.")
  local amt_ethos = assert(tonumber(msg.Tags["Amount-Ethos"]), "Invalid Amount-Ethos.")
Use code with caution.
assert(not State.Blacklist[sender], "HALT (!): Sender sanctioned by 0xCLEANSE.")
assert(amt_ethos > 0, "Transfer amount must be positive.")
local amt_atomic = math.floor(amt_ethos * ATOMIC_DECIMALS + 0.5)
local sender_bal = State.Balances[sender] or 0
assert(sender_bal >= amt_atomic, "Insufficient $ETHOS balance.")
-- Execute 100% Conveyor Transfer to Recipient
State.Balances[sender]    = sender_bal - amt_atomic
State.Balances[recipient] = (State.Balances[recipient] or 0) + amt_atomic
-- Microscopic 0.025% state-update sampling fraction from Ecosystem Incentives velocity pool
local sample_atomic = math.floor(amt_atomic * 0.00025)
if sample_atomic > 0 and State.Vaults.ECOSYSTEM_INCENTIVES >= sample_atomic then
State.Vaults.ECOSYSTEM_INCENTIVES = State.Vaults.ECOSYSTEM_INCENTIVES - sample_atomic
local sixty_pct = math.floor(sample_atomic * 0.60)
local forty_pct = sample_atomic - sixty_pct
-- 60% split: 30% Sovereign State Vault + 30% split 50/50 Macro-Reserves
local state_share = math.floor(sixty_pct * 0.50)
local macro_share = sixty_pct - state_share
local disen_share = math.floor(macro_share * 0.50)
local huma_share  = macro_share - disen_share
State.Vaults.SOVEREIGN_STATE_VAULT = State.Vaults.SOVEREIGN_STATE_VAULT + state_share
State.Vaults.DISENFRANCHISE_FUND   = State.Vaults.DISENFRANCHISE_FUND + disen_share
State.Vaults.HUMAGAIA_FUND         = State.Vaults.HUMAGAIA_FUND + huma_share
State.Vaults.ARWEAVE_ENDOWMENT     = State.Vaults.ARWEAVE_ENDOWMENT + forty_pct
end
ao.send({
Target = msg.From,
Action = "Asset-Flow-Settled",
Data   = json.encode({
vector      = string.format("[%s] -> <Direct_Port> -> [%s]", sender, recipient),
amount      = amt_ethos,
parity_gbp  = string.format("£%.2f", amt_ethos * 0.01),
slippage    = "0.00%"
})
})
end)
-- EBNF-SANDBOX-2026 & Live Container Compiler / Validator
Handlers.add("CompileEBNF", Handlers.utils.hasMatchingTag("Action", "Compile-EBNF"), function(msg)
local mode       = msg.Tags["Mode"] or "DRYRUN" -- "DRYRUN" (Test Bed) or "COMMIT" (Live Pin)
local creator    = msg.Tags["Creator-Anchor"] or GENESIS_CREATOR
local parsed, err = parse_and_validate_ebnf(msg.Data)
if not parsed then
ao.send({
Target = msg.From,
Action = "EBNF-Validation-Failed",
Data   = json.encode({ valid = false, error = err })
})
return
end
if mode == "COMMIT" then
State.ScriptRegistry[parsed.sha256] = {
creator     = creator,
genesis     = GENESIS_CREATOR,
facilitator = msg.Tags["Facilitator-ECTSC-Key"],
bytes       = parsed.bytes,
pinned_at   = msg.Timestamp
}
end
ao.send({
Target = msg.From,
Action = "EBNF-Validation-Passed",
Data   = json.encode({
valid       = true,
mode        = mode,
bytes_used  = parsed.bytes,
bytes_cap   = MAX_STACK_BYTES,
sha256      = parsed.sha256,
shells      = #parsed.shells,
ports       = #parsed.ports,
modifier    = parsed.modifier or "NONE",
attribution = "Section 4.7 Locked (" .. GENESIS_CREATOR .. " + " .. creator .. ")"
})
})
end)
-- ETHOS-CONCILIUM Dynamic Congestion Evaluator: S = max(0, Vf - Ti) (Sec. 16.4)
Handlers.add("ConciliumPulse", Handlers.utils.hasMatchingTag("Action", "Concilium-Pulse"), function(msg)
local Vf = tonumber(msg.Tags["Velocity-Vf"]) or 0
local Ti = tonumber(msg.Tags["Threshold-Ti"]) or 2500
local S  = math.max(0, Vf - Ti)
ao.send({
Target = msg.From,
Action = "Concilium-State",
Data   = json.encode({
Vf              = Vf,
Ti              = Ti,
congestion_S    = S,
parallel_scale  = S > 0 and "UP_REGULATE_AO_WORKERS (^)" or "NOMINAL_ZERO_GAS",
node_health_bps = State.NodeHealthBps
})
})
end)
