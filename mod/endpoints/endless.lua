-- src/lua/endpoints/endless.lua  (LOCAL ADDITION)
-- After winning, close the win overlay and unpause so endless mode can continue.
---@type Endpoint
return {
  name = "endless",
  description = "Close the win overlay / unpause to continue in endless mode",
  schema = {},
  requires_state = nil,
  execute = function(_, send_response)
    if G.OVERLAY_MENU then
      pcall(function() G.FUNCS.exit_overlay_menu() end)
    end
    G.SETTINGS.paused = false
    if G.CONTROLLER then G.CONTROLLER.locked = false end
    send_response({ closed = true, paused = G.SETTINGS.paused, overlay = G.OVERLAY_MENU ~= nil, state = G.STATE })
  end,
}
