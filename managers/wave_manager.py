class WaveManager:

    def __init__(self):

        self.wave = 1

        self.enemies_to_spawn = 5

        self.enemies_spawned = 0

        self.enemies_killed = 0

        self.wave_finished = False

    def enemy_spawned(self):

        self.enemies_spawned += 1

    def enemy_killed(self):

        self.enemies_killed += 1

    def can_spawn(self):

        return self.enemies_spawned < self.enemies_to_spawn

    def update(self):

        if self.enemies_killed >= self.enemies_to_spawn:

            self.wave += 1

            self.enemies_to_spawn += 5

            self.enemies_spawned = 0

            self.enemies_killed = 0

            self.wave_finished = True

        else:

            self.wave_finished = False