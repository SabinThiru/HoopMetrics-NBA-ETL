USE nba_player_efficiency;

-- Top scorers by season
SELECT
    season,
    player_name,
    team,
    points_per_game,
    games_played
FROM player_per_game_stats
WHERE games_played >= 50
ORDER BY season, points_per_game DESC;

-- Most efficient high-volume scorers
SELECT
    p.season,
    p.player_name,
    p.team,
    p.points_per_game,
    a.true_shooting_pct,
    a.usage_pct,
    a.player_efficiency_rating
FROM player_per_game_stats p
JOIN player_advanced_stats a
    ON p.player_name = a.player_name
    AND p.season = a.season
    AND p.team = a.team
WHERE p.games_played >= 50
  AND p.points_per_game >= 20
ORDER BY a.true_shooting_pct DESC;

-- Best all-around advanced stat players
SELECT
    a.season,
    a.player_name,
    a.team,
    p.points_per_game,
    p.rebounds_per_game,
    p.assists_per_game,
    a.player_efficiency_rating,
    a.win_shares,
    a.box_plus_minus,
    a.value_over_replacement
FROM player_advanced_stats a
JOIN player_per_game_stats p
    ON a.player_name = p.player_name
    AND a.season = p.season
    AND a.team = p.team
WHERE p.games_played >= 50
ORDER BY a.value_over_replacement DESC;

-- High usage, low efficiency players
SELECT
    a.season,
    a.player_name,
    a.team,
    p.points_per_game,
    a.usage_pct,
    a.true_shooting_pct
FROM player_advanced_stats a
JOIN player_per_game_stats p
    ON a.player_name = p.player_name
    AND a.season = p.season
    AND a.team = p.team
WHERE p.games_played >= 50
  AND a.usage_pct >= 25
ORDER BY a.true_shooting_pct ASC;

-- Season-over-season scoring improvement
SELECT
    current.season,
    current.player_name,
    current.team,
    previous.points_per_game AS previous_ppg,
    current.points_per_game AS current_ppg,
    current.points_per_game - previous.points_per_game AS ppg_increase
FROM player_per_game_stats current
JOIN player_per_game_stats previous
    ON current.player_name = previous.player_name
    AND current.season = previous.season + 1
WHERE current.games_played >= 50
  AND previous.games_played >= 50
ORDER BY ppg_increase DESC;

--
SELECT
    season,
    player_name,
    team,
    points_per_game,
    AVG(points_per_game) OVER (
        PARTITION BY player_name
        ORDER BY season
        ROWS BETWEEN 1 PRECEDING AND CURRENT ROW
    ) AS two_season_avg_ppg
FROM player_per_game_stats
WHERE games_played >= 50
ORDER BY player_name, season;