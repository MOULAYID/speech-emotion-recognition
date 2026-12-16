var audio_context;
var recorder;
var audio_blob;
var base_url = (window.location.protocol === "file:") ? "http://127.0.0.1:5000" : window.location.origin;
var confirm_recom = false


// new edit 
var gumStream; //stream from getUserMedia()
var rec; //Recorder.js object
var input; //MediaStreamAudioSourceNode we'll be recording

// shim for AudioContext when it's not avb. 
var AudioContext = window.AudioContext || window.webkitAudioContext;
var audioContext //audio context to help us record
///// end nex edit

/**
 * Michrophone code
 */
function __log(e, data) {
    console.log("\n" + e + " " + (data || ''));
}

function startUserMedia(stream) {
    var input = audio_context.createMediaStreamSource(stream);
    __log('Media stream created.');

    // Uncomment if you want the audio to feedback directly
    //input.connect(audio_context.destination);
    //__log('Input connected to audio context destination.');

    recorder = new Recorder(input);
    __log('Recorder initialised.');
}

function startRecording() {

    __log('Recording...');

    /*
    	Simple constraints object, for more advanced audio features see
    	https://addpipe.com/blog/audio-constraints-getusermedia/
    */

    var constraints = {
        audio: true,
        video: false
    }


    /*
    	We're using the standard promise based getUserMedia() 
    	https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia
	*/

    navigator.mediaDevices.getUserMedia(constraints).then(function (stream) {
        console.log("getUserMedia() success, stream created, initializing Recorder.js ...");

        /*
        	create an audio context after getUserMedia is called
        	sampleRate might change after getUserMedia is called, like it does on macOS when recording through AirPods
        	the sampleRate defaults to the one set in your OS for your playback device
        */
        audioContext = new AudioContext();

        /*  assign to gumStream for later use  */
        gumStream = stream;

        /* use the stream */
        input = audioContext.createMediaStreamSource(stream);

        /* 
        	Create the Recorder object and configure to record mono sound (1 channel)
        	Recording 2 channels  will double the file size
        */
        rec = new Recorder(input, {
            numChannels: 1
        })

        //start the recording process
        rec.record()

        console.log("Recording started");

    }).catch(function (err) {
        __log(err);
    });
}

function stopRecording(button) {
    __log('Stopped recording.');
    //tell the recorder to stop the recording
    if (rec) {
        rec.stop();
        //create the wav blob and pass it on to createDownloadLink
        rec.exportWAV(createDownloadLink);
    }

    //stop microphone access
    if (gumStream) {
        gumStream.getAudioTracks().forEach(function (track) {
            track.stop();
        });
    }
}

function createDownloadLink(blob) {
    __log("creating link...");

    audio_blob = blob;
    var url = URL.createObjectURL(blob);
    var au = document.createElement('audio');
    var recordingsListEl = document.getElementById('recordingslist');

    au.controls = true;
    au.src = url;
    if (recordingsListEl) {
        while (recordingsListEl.firstChild) {
            recordingsListEl.removeChild(recordingsListEl.firstChild);
        }
        recordingsListEl.appendChild(au);
    }
}
/**
 * Filling html code
 */

function fillIntro(data) {
    data = data[0];

    code = `
    <div class="row">
    <div class="col-12 col-sm-4 col-md-3">
      <img class="card-img-top" src="` + data.poster + `" alt="Card image cap" id="picked-movie-poster">
    </div>
    <div class="col-12 col-sm-8 col-md-9">
      <div class="card-body">
        <h2 class="card-title">` + data.title + ` ( ` + data.year + ` )</h2>
        <p class="card-text">` + data.description + `</p>
        <a href="#" class="btn">Read More</a>
      </div>
    </div>
  </div>`;
    $("#intro-sec .card").html(code);
}

function fillTrending(data) {
    var code = "";
    data.forEach(function (elem) {
        code += `
        <div class="item">
        <div class="row">
          <div class="col-12 col-sm-6 col-md-4">
            <img src="` + elem.poster_big + `" alt="" class="thumbnail">
          </div>
          <div class="col-12 col-sm-6 col-md-8 ">
            <div class="poster-description">
              <h3>` + elem.title + `</h3>
              <span class="badge mr-1 badge-outline-primary">` + elem.quality + `</span>
              <span class="badge mr-1 badge-outline-primary">` + elem.ranke + `</span>
              <span class="badge mr-1 badge-primary">` + elem.rate + `</span>
              <br>
              ` + elem.description + `
            </div>
          </div>
        </div>
      </div>`;
    });
    $('#treanding-movies .container').html(code);
}

function fillMovies(data) {
    var code = "";

    data.forEach(function (elem) {
        code += `            
        <div class="col-6 col-md-3">
        <div class="poster">
          <div class="poster-hover">
            <img class="icon mic-icon" data-toggle="modal" data-target="#siri">
            <img class="icon plus-icon">
          </div>
          <a href="" class="poster-link">
            <img src="` + elem.poster + `" class="poster">
          </a>
          <a href="" class="poster-title">` + elem.title + `</a>
          <p>
            <a href="">` + elem.type + `</a>
          </p>
        </div>
      </div>`;
    });
    $("#movies-list").html(code);
}

function fillAll() {
    // filling the inro
    $.ajax({
        type: 'GET',
        url: base_url + '/pick-movie',
        contentType: 'application/json',

        xhrFields: {
            // 'Access-Control-Allow-Credentials: true'.
            withCredentials: false
        },

        headers: {
            "Access-Control-Allow-Origin": true
        },

        success: function (data) {
            fillIntro(data);
            console.log("done filling the intro!");
        },

        error: function (request, status, error) {
            console.log(status);
            console.log(error);
            console.log(request.responseText);
        }
    });

    // filling the treanding
    $.ajax({
        type: 'GET',
        url: base_url + '/top-movies',
        contentType: 'application/json',

        xhrFields: {
            // 'Access-Control-Allow-Credentials: true'.
            withCredentials: false
        },

        headers: {
            "Access-Control-Allow-Origin": true
        },

        success: function (data) {
            fillTrending(data);
            console.log("done filling the treanding!");
        },

        error: function (request, status, error) {
            console.log(status);
            console.log(error);
            console.log(request.responseText);
        }
    });

    //filling the movies
    $.ajax({
        type: 'GET',
        url: base_url + '/movies',
        contentType: 'application/json',

        xhrFields: {
            // 'Access-Control-Allow-Credentials: true'.
            withCredentials: false
        },

        headers: {
            "Access-Control-Allow-Origin": true
        },

        success: function (data) {
            fillMovies(data)
            console.log("done!");
        },

        error: function (request, status, error) {
            console.log(status);
            console.log(error);
            console.log(request.responseText);
        }
    });
}

function fillReco(data) {
    var code = "";
    data.forEach(function (elem) {
        code += `
        <div class="item">
        <div class="row">
          <div class="col-12 col-md-2 poster">
            <img src="` + elem.poster + `" alt="">
          </div>
          <div class="col context">
            <h3>` + elem.title + `</h3>
            <div class="info">
              (` + elem.year + `)
              <a href="">` + elem.type + `</a>
            </div>
            <div class="badges">
              <span class="badge mr-1 badge-outline-primary">` + elem.quality + `</span>
              <span class="badge mr-1 badge-primary">` + elem.rate + `</span>
            </div>
            <hr>
            ` + elem.description + `
          </div>
        </div>
      </div>`;
    });
    $('#reco-items').html(code);
}

/**
 * other functions
 */
function confirmReco(string, success) {
    if (success) {
        $("#audio-uploader").html("yes")
        string = "Did you say:<br><em>" + string + "</em>";
        confirm_recom = true
    }
    $("#recordingresult").html(string)
}

/**
 * Main code
 */

window.onload = function init() {

    /**
     * design
     */
    $("body nav .search .icon.search-icon").click(function () {
        $("body nav .search input.search-input").toggleClass("active");
        $("body nav .search input.search-input").focus();
    });

    /**
     * code
     */
    fillAll();

    $("#model-mic").click(function () {

        $(this).toggleClass("active");

        if ($(this).hasClass("active")) {
            $(".siri-model .mic-context").html("<em>Say something...</em>");
            $("#recordingresult").html("");
            $("#audio-uploader").html("Send!");
            confirm_recom = false;
            startRecording();
        } else {
            $(".siri-model .mic-context").html("Press the microphone icon to start a new recording!<br>previous record:");
            stopRecording();
        }
    });

    // uploading the record

    $("#audio-uploader").click(function () {

        if (!confirm_recom) {
            if (audio_blob == null) {
                confirmReco("Please record audio first!", false);
                return;
            }
            var formData = new FormData();

            formData.append('file', audio_blob);

            $.ajax(base_url + '/reco', {
                method: "POST",

                data: formData,

                processData: false,

                contentType: false,

                xhrFields: {
                    // 'Access-Control-Allow-Credentials: true'.
                    withCredentials: false
                },

                headers: {
                    "Access-Control-Allow-Origin": true
                },

                success: function (response) {
                    confirmReco(response.result, true);
                    console.log("file uploaded sucessfully");
                    console.log(response);

                },
                error: function (response) {
                    confirmReco("Error! couldn't send the record to the server", false);
                    console.log("error! while uploading audio");
                    console.log(response);
                }
            });
        }
        //if the button is clicked to confirm request
        else {

            $.ajax(base_url + '/suggest', {
                method: "POST",

                processData: false,

                contentType: false,

                xhrFields: {
                    // 'Access-Control-Allow-Credentials: true'.
                    withCredentials: false
                },

                headers: {
                    "Access-Control-Allow-Origin": true
                },

                success: function (data) {
                    fillReco(data)
                    $('#siri').modal('hide')
                    $('#recoModal').modal('show')

                },
                error: function (response) {
                    console.log("error! while getting suggestions.");
                    console.log(response);
                }
            });
        }

    });
    $('#reload-suggestions').click(function () {
        $.ajax(base_url + '/suggest', {
            method: "POST",

            processData: false,

            contentType: false,

            xhrFields: {
                // 'Access-Control-Allow-Credentials: true'.
                withCredentials: false
            },

            headers: {
                "Access-Control-Allow-Origin": true
            },

            success: function (data) {
                fillReco(data)
            },
            error: function (response) {
                $('#reload-suggestions').html("Error reloading!")
                console.log("error! while reloading suggestions.");
                console.log(response);
            }
        });
    })
};