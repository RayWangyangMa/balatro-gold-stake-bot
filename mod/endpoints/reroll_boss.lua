-- src/lua/endpoints/reroll_boss.lua  (LOCAL ADDITION)
-- Reroll the boss blind (Director's Cut / Retcon) from BLIND_SELECT.

---@type Endpoint
return {
  name = "reroll_boss",
  description = "Reroll the boss blind (needs Director's Cut or Retcon, $10)",
  schema = {},
  requires_state = { G.STATES.BLIND_SELECT },
  execute = function(_, send_response)
    local used = G.GAME.used_vouchers or {}
    local retcon = used["v_retcon"]
    local cut = used["v_directors_cut"]
    if not (cut or retcon) then
      send_response({ message = "Need Director's Cut or Retcon", name = BB_ERROR_NAMES.NOT_ALLOWED })
      return
    end
    if G.GAME.round_resets.boss_rerolled and not retcon then
      send_response({ message = "Boss already rerolled this ante", name = BB_ERROR_NAMES.NOT_ALLOWED })
      return
    end
    if (G.GAME.dollars - (G.GAME.bankrupt_at or 0)) < 10 then
      send_response({ message = "Not enough money ($10)", name = BB_ERROR_NAMES.NOT_ALLOWED })
      return
    end
    local old = G.GAME.round_resets.blind_choices.Boss
    G.FUNCS.reroll_boss()
    local t0 = G.TIMERS.REAL
    G.E_MANAGER:add_event(Event({
      trigger = "condition",
      blocking = false,
      func = function()
        local changed = G.GAME.round_resets.blind_choices.Boss ~= old
        local settled = G.STATE == G.STATES.BLIND_SELECT and G.blind_select_opts ~= nil
          and not G.CONTROLLER.locked and (G.TIMERS.REAL - t0) > 1.0
        if changed and settled then
          send_response(BB_GAMESTATE.get_gamestate())
          return true
        end
        return false
      end,
    }))
  end,
}
