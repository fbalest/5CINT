package myrobots;

import robocode.*;

public class MyFirstBot extends Robot {
    @Override
    public void run() {
        while (true) {
            ahead(100);       // avanti
            turnGunRight(360); // gira il cannone
            back(100);        // indietro
            turnGunRight(360);
        }
    }

    @Override
    public void onScannedRobot(ScannedRobotEvent e) {
        fire(1); // spara con potenza 1
    }
}
