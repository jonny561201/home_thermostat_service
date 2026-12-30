# Project Purpose #
- Raspberry Pi service that runs the home thermostat for the home automation hub
- Pairs with the hub once over mDNS: `POST /register` returns an API key only while the device is unpaired, then returns 409
- Receives target temperature, mode and schedule updates from the hub over RabbitMQ
- Exposes API key protected thermostat status (`/thermostat/status`) to the hub

# Deployment #
1. Copy startService.sh to `/home/pi/` directory
    * execute `chmod +x startService.sh` to make it executable
2. Execute `startService.sh` file to create service
    * stops service if it is running
    * clones repo down if doesnt initially exist
    * does a pip install of all production dependencies
    * creates environment variable file `/home/pi/home_thermostat_service/serviceEnvVariables` with the queue credentials
    * copies `homeThermostat.service` file into systemd
    * registers and configures service
    * reboots the device
    * application will run on boot and pull in environment variables file

# Development #
1. After cloning repo:
    * create virtual environment: `virtualenv venv`
    * activate virtual environment: `source ./venv/bin/activate`
    * install production dependencies: `pip install -Ur requirements.txt`
    * install test dependencies: `pip install -Ur requirements_test.txt`
2. Create `settings.local.json` (same shape as `settings.development.json`) with local queue credentials
3. Provide any corresponding test coverage in directories `/test/unit` and `/test/integration`
4. Prior to committing code execute `./run_all_tests.sh`
5. Run locally with `python local_app.py`
    * delete the local `apiKey.json` to re-pair with a hub whose database was reset

# Factory Reset #
To re-pair a device with a hub that no longer has its key, on the Pi:
1. delete the file named by `ApiKeyFile` in `settings.production.json` (`/home/pi/thermostat_api_key.json`)
2. `sudo systemctl restart homeThermostat.service`
