-- src/lua/endpoints/status.lua  (LOCAL ADDITION)
-- Read-only: achievement / Steam / profile status.
---@type Endpoint
return {
  name = "status",
  description = "Read-only achievement, Steam and profile status",
  schema = {},
  requires_state = nil,
  execute = function(_, send_response)
    local earned = 0
    for _ in pairs((G.SETTINGS and G.SETTINGS.ACHIEVEMENTS_EARNED) or {}) do earned = earned + 1 end
    send_response({
      no_achievements = G.F_NO_ACHIEVEMENTS and true or false,
      smods_achievements = SMODS and SMODS.config and SMODS.config.achievements or nil,
      steam = G.STEAM ~= nil,
      profile = G.SETTINGS and G.SETTINGS.profile,
      all_unlocked = G.PROFILES and G.SETTINGS and G.PROFILES[G.SETTINGS.profile] and G.PROFILES[G.SETTINGS.profile].all_unlocked or false,
      achievements_earned_local = earned,
      seeded = G.GAME and G.GAME.seeded or false,
    })
  end,
}
