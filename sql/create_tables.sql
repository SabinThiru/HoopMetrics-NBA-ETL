USE NBAPlayerEfficiency;

DROP TABLE IF EXISTS player_per_game_stats;
DROP TABLE IF EXISTS player_advanced_stats;

CREATE TABLE player_per_game_stats (
    id INT AUTO_INCREMENT PRIMARY KEY,
    season INT,
    player_name VARCHAR(100),
    age INT,
    team VARCHAR(10),
    position VARCHAR(10),
    games_played INT,
    games_started INT,
    minutes_per_game DECIMAL(5,2),
    points_per_game DECIMAL(5,2),
    rebounds_per_game DECIMAL(5,2),
    assists_per_game DECIMAL(5,2),
    steals_per_game DECIMAL(5,2),
    blocks_per_game DECIMAL(5,2),
    turnovers_per_game DECIMAL(5,2),
    field_goal_pct DECIMAL(5,3),
    three_point_pct DECIMAL(5,3),
    free_throw_pct DECIMAL(5,3)
);

CREATE TABLE player_advanced_stats (
    id INT AUTO_INCREMENT PRIMARY KEY,
    season INT,
    player_name VARCHAR(100),
    team VARCHAR(10),
    player_efficiency_rating DECIMAL(6,2),
    true_shooting_pct DECIMAL(6,3),
    usage_pct DECIMAL(6,2),
    win_shares DECIMAL(6,2),
    box_plus_minus DECIMAL(6,2),
    value_over_replacement DECIMAL(6,2)
);