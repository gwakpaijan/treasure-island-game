let stage = 1;

function choose(choice){

    const story = document.getElementById("story");
    const buttons = document.getElementById("buttons");

    // STAGE 1
    if(stage === 1){

        if(choice === "enter"){
            story.innerHTML =
            "You entered the forest and got attacked by a wolf and died!<br><br>GAME OVER";

            buttons.innerHTML = "";
        }

        else if(choice === "walk"){

            story.innerHTML =
            "You found a torch and knife.<br><br>You collected all materials. Continue on beach or enter forest?";

            stage = 2;
        }
    }

    // STAGE 2
    else if(stage === 2){

        if(choice === "walk"){

            story.innerHTML =
            "You fell into a big hole and died.<br><br>GAME OVER";

            buttons.innerHTML = "";
        }

        else if(choice === "enter"){

            story.innerHTML =
            "You entered the forest and got attacked by a wolf.<br><br>Fight or Run?";

            buttons.innerHTML = `
                <button onclick="choose('fight')">Fight</button>
                <button onclick="choose('run')">Run</button>
            `;

            stage = 3;
        }
    }

    // STAGE 3
    else if(stage === 3){

        if(choice === "run"){

            story.innerHTML =
            "While running you were bitten by a snake and died.<br><br>GAME OVER";

            buttons.innerHTML = "";
        }

        else if(choice === "fight"){

            story.innerHTML =
            "You killed the wolf.<br><br>After killing the wolf you see two paths:<br>One dark road and one open land.";

            buttons.innerHTML = `
                <button onclick="choose('road')">Road</button>
                <button onclick="choose('open')">Open Land</button>
            `;

            stage = 4;
        }
    }

    // STAGE 4
    else if(stage === 4){

        if(choice === "open"){

            story.innerHTML =
            "You entered the open land but it was a pirate trap filled with spikes.<br><br>GAME OVER";

            buttons.innerHTML = "";
        }

        else if(choice === "road"){

            story.innerHTML =
            "You turn on the torch and walk toward an old worn down house.<br><br>Enter the hut or keep walking?";

            buttons.innerHTML = `
                <button onclick="choose('enter_hut')">Enter Hut</button>
                <button onclick="choose('walk_away')">Keep Walking</button>
            `;

            stage = 5;
        }
    }

    // STAGE 5
    else if(stage === 5){

        if(choice === "walk_away"){

            story.innerHTML =
            "Your torch dies and you fall from a hill.<br><br>GAME OVER";

            buttons.innerHTML = "";
        }

        else if(choice === "enter_hut"){

            story.innerHTML =
            "You see a large door with a riddle written on it.<br><br>" +
            "I speak without a mouth and hear without ears.<br>" +
            "I have no body, but I come alive with wind.<br><br>" +
            "What am I?";

            buttons.innerHTML = `
                <button onclick="choose('echo')">Echo</button>
                <button onclick="choose('fire')">Fire</button>
                <button onclick="choose('wind')">Wind</button>
            `;

            stage = 6;
        }
    }

    // STAGE 6
    else if(stage === 6){

        if(choice === "echo"){

            story.innerHTML =
            "The door opens and there lies the pirate treasure.<br><br>YOU WON!!!! 🏴‍☠️💰";

            buttons.innerHTML = "";
        }

        else{

            story.innerHTML =
            "Wrong answer.<br><br>Arrows pierce your body from all directions.<br><br>GAME OVER";

            buttons.innerHTML = "";
        }
    }
}