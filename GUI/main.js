$(document).ready(function () {

    $('.text').textillate({
        loop: true,
        sync: true,
        in: {
            effect: "bounceIn",
        },
        out: {
            effect: "bounceOut",
        },

    });


    //  result-message animation
    $('.display-message').textillate({
        loop: true,
        sync: true,
        in: {
            effect: "fadeInUp",
            sync: true,
        },
        out: {
            effect: "fadeOutUp",
            sync: true,
        },

    });

    //mic-btn click event
    $("#MicBtn").click(function () { 
        
        
        $("#frontpg").attr("hidden", true);
        $("#onprocess").attr("hidden", false);
        eel.AllCommands()()
       
        
    });

     // to play assisatnt 
     function PlayAssistant(message) {

        if (message != "") {

            $("#frontpg").attr("hidden", true);
            $("#onprocess").attr("hidden", false);
            eel.AllCommands(message);
            $("#chatbox").val("")
            

        }

    }
    
    // send button event handler
    $("#SendBtn").click(function () {
    
        let message = $("#chatbox").val()
        PlayAssistant(message)
    
    });
    

    // enter press event handler on chat box
    $("#chatbox").keypress(function (e) {
        key = e.which;
        if (key == 13) {
            let message = $("#chatbox").val()
            PlayAssistant(message)
        }
    });
});