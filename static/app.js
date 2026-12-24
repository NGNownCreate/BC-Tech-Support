(() => {
  const LANG_NAMES = {
    en: "English",
    ta: "தமிழ் (Tamil)",
    te: "తెలుగు (Telugu)",
    hi: "हिन्दी (Hindi)",
  };

  const GUIDE_I18N = {
    en: {
      title: "How to Use — Step by Step",
      s1t: "Select Language",
      s1d: "Tap English, தமிழ், తెలుగు, or हिन्दी at the top.",
      s2t: "Enter Your Error",
      s2d: "Type the error code, record/upload a Voice Note, or upload a Screenshot.",
      s3t: "Listen & Fix",
      s3d: "Press Play to hear the voice-note solution (or download MP3) and follow the steps.",
      s4t: "Not Identified?",
      s4d: "Verify and retry once. If still not found on the 2nd try, it escalates to our support team with a ticket ID.",
    },
    ta: {
      title: "பயன்படுத்தும் முறை — படிப்படியாக",
      s1t: "மொழியைத் தேர்ந்தெடுக்கவும்",
      s1d: "மேலே உள்ள English, தமிழ், తెలుగు, அல்லது हिन्दी என்பதைத் தட்டவும்.",
      s2t: "பிழையை உள்ளிடவும்",
      s2d: "பிழைக் குறியீட்டை டைப் செய்யவும், Voice Note பதிவு/பதிவேற்றம் செய்யவும், அல்லது Screenshot பதிவேற்றவும்.",
      s3t: "கேட்டு சரிசெய்யவும்",
      s3d: "Play அழுத்தி குரல் தீர்வைக் கேட்கவும் (அல்லது MP3 பதிவிறக்கவும்) மற்றும் படிகளைப் பின்பற்றவும்.",
      s4t: "பிழை கண்டறியப்படவில்லையா?",
      s4d: "ஒருமுறை சரிபார்த்து மீண்டும் முயற்சிக்கவும். 2வது முறையும் கிடைக்கவில்லை என்றால், Ticket ID உடன் எங்கள் சப்போர்ட் குழுவிற்கு அனுப்பப்படும்.",
    },
    te: {
      title: "ఉపయోగించే విధానం — దశలవారీగా",
      s1t: "భాషను ఎంచుకోండి",
      s1d: "పైన ఉన్న English, தமிழ், తెలుగు, లేదా हिन्दी పై నొక్కండి.",
      s2t: "మీ లోపాన్ని నమోదు చేయండి",
      s2d: "ఎర్రర్ కోడ్ టైప్ చేయండి, Voice Note రికార్డ్/అప్‌లోడ్ చేయండి, లేదా Screenshot అప్‌లోడ్ చేయండి.",
      s3t: "విని పరిష్కరించండి",
      s3d: "Play నొక్కి వాయిస్ నోట్ పరిష్కారాన్ని వినండి (లేదా MP3 డౌన్‌లోడ్ చేయండి) మరియు సూచనలను పాటించండి.",
      s4t: "లోపం గుర్తించబడలేదా?",
      s4d: "ఒకసారి సరిచూసి మళ్లీ ప్రయత్నించండి. 2వ సారి కూడా దొరకకపోతే, Ticket ID తో మా సపోర్ట్ టీమ్‌కు పంపబడుతుంది.",
    },
    hi: {
      title: "उपयोग करने का तरीका — चरण दर चरण",
      s1t: "भाषा चुनें",
      s1d: "ऊपर English, தமிழ், తెలుగు, या हिन्दी पर टैप करें।",
      s2t: "अपनी त्रुटि दर्ज करें",
      s2d: "एरर कोड टाइप करें, Voice Note रिकॉर्ड/अपलोड करें, या Screenshot अपलोड करें।",
      s3t: "सुनें और समाधान करें",
      s3d: "Play दबाकर वॉइस नोट समाधान सुनें (या MP3 डाउनलोड करें) और बताए गए चरण अपनाएँ।",
      s4t: "त्रुटि पहचान नहीं हुई?",
      s4d: "एक बार जाँचकर दोबारा प्रयास करें। दूसरी बार भी न मिलने पर Ticket ID के साथ हमारी सपोर्ट टीम को भेज दिया जाएगा।",
    },
  };

  function updateGuideLang() {
    const g = GUIDE_I18N[state.lang] || GUIDE_I18N.en;
    const set = (id, val) => { const el = $(id); if (el) el.textContent = val; };
    set("guideTitle", g.title);
    set("gStep1Title", g.s1t);
    set("gStep1Desc", g.s1d);
    set("gStep2Title", g.s2t);
    set("gStep2Desc", g.s2d);
    set("gStep3Title", g.s3t);
    set("gStep3Desc", g.s3d);
    set("gStep4Title", g.s4t);
    set("gStep4Desc", g.s4d);
  }

  const WAVE_HEIGHTS = [
    28, 45, 72, 38, 88, 60, 42, 95, 58, 76, 36, 84, 52, 68, 92, 48,
    30, 74, 62, 86, 40, 66, 98, 54, 46, 80, 60, 34, 70, 50, 82, 44,
    64, 38, 76, 56, 42, 68, 32, 48,
  ];

  const SPEEDS = [1, 1.25, 1.5];

  const initialLang =
    window.BC_USER && ["en", "ta", "te", "hi"].includes(window.BC_USER.lang)
      ? window.BC_USER.lang
      : "en";

  let state = {
    lang: initialLang,
    gender: "female",
    currentError: null,
    isEscalated: false,
    unidentifiedKind: null, // "verify" | "escalate" | null
    unidentifiedAttempts: 0,
    lastUnidentifiedQuery: "",
    lastInputMode: "text",
    assignedEmployee: null,
    category: "all",
    directory: [],
    selectedImage: null,
    speedIndex: 0,
    mediaRecorder: null,
    recordedChunks: [],
    timerInterval: null,
    recordSeconds: 0,
  };

  // Elements
  const $ = (id) => document.getElementById(id);
  const audioEl = $("audioEl");
  const escAudioEl = $("escAudioEl");
  const vnWave = $("vnWave");
  const escWave = $("escWave");
  const statusBanner = $("statusBanner");

  // Build waveform bars for both solution and escalation players
  [vnWave, escWave].forEach((container) => {
    WAVE_HEIGHTS.forEach((h, idx) => {
      const bar = document.createElement("div");
      bar.className = "vn-bar";
      bar.style.height = `${Math.max(18, h)}%`;
      bar.dataset.index = idx;
      container.appendChild(bar);
    });
  });

  function showStatus(msg, type = "info") {
    if (!msg) {
      statusBanner.classList.add("hidden");
      return;
    }
    statusBanner.textContent = msg;
    statusBanner.className = "status-banner";
    if (type === "error") statusBanner.classList.add("error");
    if (type === "success") statusBanner.classList.add("success");
    statusBanner.classList.remove("hidden");
  }

  function formatTime(sec) {
    if (!isFinite(sec) || sec < 0) return "0:00";
    const m = Math.floor(sec / 60);
    const s = Math.floor(sec % 60);
    return `${m}:${String(s).padStart(2, "0")}`;
  }

  function updateWaveProgress() {
    const bars = vnWave.querySelectorAll(".vn-bar");
    const dur = audioEl.duration || 0;
    const pct = dur > 0 ? audioEl.currentTime / dur : 0;
    const activeCount = Math.floor(pct * bars.length);
    bars.forEach((b, i) => b.classList.toggle("active", i < activeCount));
    $("vnCurrent").textContent = formatTime(audioEl.currentTime);
    $("vnDuration").textContent = formatTime(dur);
  }

  function setPlayUI(playing) {
    $("vnPlayIcon").classList.toggle("hidden", playing);
    $("vnPauseIcon").classList.toggle("hidden", !playing);
  }

  function loadAudio(audioMeta, autoPlay = false) {
    if (!audioMeta || !audioMeta.url) {
      $("vnVoiceTag").textContent = "Voice note unavailable";
      $("vnPlayBtn").disabled = true;
      return;
    }
    audioEl.src = audioMeta.url;
    audioEl.playbackRate = SPEEDS[state.speedIndex];
    audioEl.load();
    $("vnPlayBtn").disabled = false;
    $("vnDownloadBtn").href = `${audioMeta.url}?download=1`;
    $("vnVoiceTag").textContent = `${LANG_NAMES[state.lang]} • ${audioMeta.voice}`;
    setPlayUI(false);
    updateWaveProgress();

    if (autoPlay) {
      const p = audioEl.play();
      if (p && typeof p.catch === "function") {
        p.catch(() => {
          $("vnVoiceTag").textContent = `Tap Play to hear (${LANG_NAMES[state.lang]})`;
        });
      }
    }
  }

  function updateEscWaveProgress() {
    const bars = escWave.querySelectorAll(".vn-bar");
    const dur = escAudioEl.duration || 0;
    const pct = dur > 0 ? escAudioEl.currentTime / dur : 0;
    const activeCount = Math.floor(pct * bars.length);
    bars.forEach((b, i) => b.classList.toggle("active", i < activeCount));
    $("escCurrent").textContent = formatTime(escAudioEl.currentTime);
    $("escDuration").textContent = formatTime(dur);
  }

  function setEscPlayUI(playing) {
    $("escPlayIcon").classList.toggle("hidden", playing);
    $("escPauseIcon").classList.toggle("hidden", !playing);
  }

  function loadEscAudio(audioMeta, autoPlay = false) {
    if (!audioMeta || !audioMeta.url) {
      $("escVoiceTag").textContent = "Escalation voice note unavailable";
      $("escPlayBtn").disabled = true;
      return;
    }
    audioEl.pause();
    escAudioEl.src = audioMeta.url;
    escAudioEl.load();
    $("escPlayBtn").disabled = false;
    $("escDownloadBtn").href = `${audioMeta.url}?download=1`;
    $("escVoiceTag").textContent = `${LANG_NAMES[state.lang]} • ${audioMeta.voice}`;
    setEscPlayUI(false);
    updateEscWaveProgress();

    if (autoPlay) {
      const p = escAudioEl.play();
      if (p && typeof p.catch === "function") {
        p.catch(() => {
          $("escVoiceTag").textContent = `Tap Play to hear (${LANG_NAMES[state.lang]})`;
        });
      }
    }
  }

  async function refreshEscalationVoice(autoPlay = false) {
    const kind = state.unidentifiedKind || "escalate";
    $("escVoiceTag").textContent = `Generating ${LANG_NAMES[state.lang]} voice note...`;
    $("escPlayBtn").disabled = true;
    try {
      const res = await fetch("/api/escalation-tts", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ lang: state.lang, gender: state.gender, kind }),
      });
      const data = await res.json();
      if (!data.ok) throw new Error(data.error || "TTS failed");
      $("escLangLabel").textContent =
        kind === "verify"
          ? `Please Verify Message (${LANG_NAMES[state.lang]})`
          : `Escalation Message (${LANG_NAMES[state.lang]})`;
      $("noMatchMessage").textContent = data.message;
      loadEscAudio(data.audio, autoPlay);
    } catch (err) {
      $("escVoiceTag").textContent = "Voice note failed: " + err.message;
    }
  }

  function renderResult(payload, sourceLabel = "") {
    if (!payload.found || !payload.match) {
      state.currentError = null;
      state.isEscalated = true;
      audioEl.pause();
      $("resultCard").classList.add("hidden");
      const card = $("noMatchCard");
      card.classList.remove("hidden");

      const isEscalatedNow = Boolean(payload.escalated);
      state.unidentifiedKind = isEscalatedNow ? "escalate" : "verify";
      state.lastUnidentifiedQuery = payload.query || "Unidentified error";

      const empBox = $("supportEmpBox");
      const tokenConfirmBox = $("tokenConfirmBox");
      if (tokenConfirmBox) tokenConfirmBox.classList.add("hidden");

      if (isEscalatedNow) {
        // Reset counter after escalation so next unknown error starts cleanly at Attempt 1
        state.unidentifiedAttempts = 0;
        card.classList.remove("retry-mode");
        $("escStatusBadge").className = "badge badge-escalate";
        $("escStatusBadge").textContent = payload.ticket_id
          ? "Token Raised"
          : "Escalate to Support Team";
        if (payload.ticket_id) {
          $("escTicketBadge").textContent = `Token ${payload.ticket_id}`;
          $("escTicketBadge").classList.remove("hidden");
        } else {
          $("escTicketBadge").classList.add("hidden");
        }
        $("escTitle").textContent = "Error Not Found — Raise Token to Support Team";
        $("escLangLabel").textContent = `Escalation Message (${LANG_NAMES[state.lang]})`;

        // Populate assigned support employee box & Raise Token button
        const emp = payload.assigned_employee;
        if (emp && empBox) {
          state.assignedEmployee = emp;
          $("empAvatar").textContent = (emp.name || "S").charAt(0).toUpperCase();
          $("empName").textContent = emp.name;
          $("empRole").textContent = emp.role || "BC Technical Support";
          $("empPhone").textContent = emp.display_phone || `+${emp.phone}`;
          $("raiseTokenBtn").disabled = false;
          $("raiseTokenLabel").textContent = `Raise Token & WhatsApp ${emp.name}`;
          empBox.classList.remove("hidden");
        }
      } else {
        card.classList.add("retry-mode");
        $("escStatusBadge").className = "badge badge-retry";
        $("escStatusBadge").textContent = "Attempt 1 of 2 — Verify & Retry";
        $("escTicketBadge").classList.add("hidden");
        $("escTitle").textContent = "Error Not Found — Please Verify Once Again";
        $("escLangLabel").textContent = `Please Verify Message (${LANG_NAMES[state.lang]})`;
        if (empBox) empBox.classList.add("hidden");
      }

      $("escQueryLine").textContent = payload.query
        ? isEscalatedNow
          ? `Unidentified error escalated: "${payload.query}"`
          : `Could not match: "${payload.query}". Please check and try once again — if it still fails, we will escalate it to our support team.`
        : "Unidentified error received";

      $("noMatchMessage").textContent =
        payload.escalation_message ||
        payload.message ||
        (isEscalatedNow
          ? "As of now, I don't have the solution for this error. I will escalate this error to our team, and they will contact you shortly."
          : "I could not identify this error. Please verify your error code or message and try once again.");

      const sugWrap = $("noMatchSuggestions");
      const sugContainer = $("noMatchSugWrap");
      sugWrap.innerHTML = "";
      const alts = payload.alternatives || [];
      if (alts.length > 0) {
        alts.forEach((alt) => {
          const b = document.createElement("button");
          b.className = "chip";
          b.textContent = `${alt.display_code} — ${alt.title}`;
          b.onclick = () => loadErrorById(alt.id);
          sugWrap.appendChild(b);
        });
        sugContainer.classList.remove("hidden");
      } else {
        sugContainer.classList.add("hidden");
      }

      const shouldAutoPlay = $("autoPlayCheck").checked;
      if (payload.audio) {
        loadEscAudio(payload.audio, shouldAutoPlay);
        showStatus(
          isEscalatedNow
            ? `Still not identified. Tap "Raise Token" below to open WhatsApp to the support team member.`
            : `Attempt 1: Please verify the error code and try once again. If it still fails, you can raise a token.`,
          "error"
        );
      } else {
        refreshEscalationVoice(shouldAutoPlay);
      }
      card.scrollIntoView({ behavior: "smooth", block: "nearest" });
      return;
    }

    const m = payload.match;
    state.currentError = m;
    state.isEscalated = false;
    state.unidentifiedKind = null;
    state.unidentifiedAttempts = 0;
    escAudioEl.pause();

    $("noMatchCard").classList.add("hidden");
    $("resultCard").classList.remove("hidden");

    $("resCode").textContent = m.display_code;
    $("resCategory").textContent = m.category_label;
    $("resSlNo").textContent = `Sl No ${m.id}`;
    $("resConfidence").textContent =
      m.confidence != null ? `${Math.round(m.confidence)}% Match` : "Matched";
    $("resTitle").textContent = m.title;
    $("resOfficialError").textContent = m.error_en;
    $("solutionLangLabel").textContent = `Solution (${LANG_NAMES[state.lang]})`;
    $("resSolution").textContent = m.solution;

    // Show official English reference toggle when viewing non-English
    const refBox = $("englishRefBox");
    if (state.lang !== "en") {
      $("resSolutionEn").textContent = m.solution_en;
      refBox.classList.remove("hidden");
    } else {
      refBox.classList.add("hidden");
    }

    // Alternatives
    const alts = payload.alternatives || [];
    const altBox = $("altMatchesBox");
    const altList = $("altMatchesList");
    altList.innerHTML = "";
    if (alts.length > 0) {
      alts.forEach((alt) => {
        const b = document.createElement("button");
        b.className = "chip";
        b.textContent = `${alt.display_code}: ${alt.title}`;
        b.onclick = () => loadErrorById(alt.id);
        altList.appendChild(b);
      });
      altBox.classList.remove("hidden");
    } else {
      altBox.classList.add("hidden");
    }

    const shouldAutoPlay = $("autoPlayCheck").checked;
    if (payload.audio) {
      loadAudio(payload.audio, shouldAutoPlay);
      showStatus(
        sourceLabel
          ? `${sourceLabel} → Matched ${m.display_code}. Voice note ready!`
          : `Matched ${m.display_code}. Voice note ready in ${LANG_NAMES[state.lang]}.`,
        "success"
      );
    } else if (payload.audio_error) {
      $("vnVoiceTag").textContent = "Audio error: " + payload.audio_error;
      showStatus(`Solution found, but voice note failed: ${payload.audio_error}`, "error");
    } else {
      refreshVoiceNoteOnly(m.id, shouldAutoPlay);
    }

    $("resultCard").scrollIntoView({ behavior: "smooth", block: "nearest" });
  }

  async function refreshVoiceNoteOnly(errorId, autoPlay = false) {
    $("vnVoiceTag").textContent = `Generating ${LANG_NAMES[state.lang]} voice note...`;
    $("vnPlayBtn").disabled = true;
    try {
      const res = await fetch("/api/tts", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          error_id: errorId,
          lang: state.lang,
          gender: state.gender,
        }),
      });
      const data = await res.json();
      if (!data.ok) throw new Error(data.error || "TTS failed");
      loadAudio(data.audio, autoPlay);
    } catch (err) {
      $("vnVoiceTag").textContent = "Voice note failed: " + err.message;
      showStatus("Voice note error: " + err.message, "error");
    }
  }

  async function matchTextQuery(query, sourceLabel = "") {
    const q = (query || "").trim();
    if (!q) {
      showStatus("Please type or paste an error code or message.", "error");
      return;
    }
    state.lastInputMode = "text";
    showStatus("Finding matching solution & generating voice note...");
    $("findTextBtn").disabled = true;
    try {
      const nextAttempt = state.unidentifiedAttempts + 1;
      const res = await fetch("/api/match", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          query: q,
          lang: state.lang,
          gender: state.gender,
          attempt: nextAttempt,
          include_audio: true,
        }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Request failed");
      if (data.needs_retry) state.unidentifiedAttempts = nextAttempt;
      renderResult(data, sourceLabel);
    } catch (err) {
      showStatus("Error: " + err.message, "error");
    } finally {
      $("findTextBtn").disabled = false;
    }
  }

  async function loadErrorById(errorId) {
    showStatus("Loading solution & generating voice note...");
    try {
      const res = await fetch(
        `/api/error/${errorId}?lang=${state.lang}&gender=${state.gender}&audio=1`
      );
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Failed to load error");
      renderResult(data);
    } catch (err) {
      showStatus("Error: " + err.message, "error");
    }
  }

  async function loadDirectory() {
    const dirList = $("dirList");
    const dirSearch = $("dirSearch");
    if (!dirList || !dirSearch) return;
    const q = (dirSearch.value || "").trim();
    const params = new URLSearchParams({
      lang: state.lang,
      category: state.category,
      q,
    });
    const res = await fetch(`/api/errors?${params}`);
    const data = await res.json();
    state.directory = data.errors || [];
    dirList.innerHTML = "";
    if (!state.directory.length) {
      dirList.innerHTML = `<p style="color:var(--muted);grid-column:1/-1;text-align:center;">No errors match "${q}".</p>`;
      return;
    }
    state.directory.forEach((item) => {
      const btn = document.createElement("button");
      btn.className = "dir-item";
      btn.type = "button";
      btn.innerHTML = `
        <div class="dir-item-top">
          <span class="dir-code">${item.display_code}</span>
          <span class="dir-sl">Sl No ${item.id}</span>
        </div>
        <div class="dir-title">${item.title}</div>
      `;
      btn.onclick = () => loadErrorById(item.id);
      dirList.appendChild(btn);
    });
  }

  // ---- Screenshot Handling ----
  function handleImageSelected(file) {
    if (!file || !file.type.startsWith("image/")) {
      showStatus("Please select a valid image file.", "error");
      return;
    }
    state.selectedImage = file;
    const url = URL.createObjectURL(file);
    $("imagePreview").src = url;
    $("dropPlaceholder").classList.add("hidden");
    $("imagePreviewWrap").classList.remove("hidden");
    scanScreenshot(file);
  }

  async function scanScreenshot(file) {
    if (!file) return;
    state.lastInputMode = "screenshot";
    showStatus("Reading text from screenshot & matching error...");
    $("scanImageBtn").disabled = true;
    const nextAttempt = state.unidentifiedAttempts + 1;
    const form = new FormData();
    form.append("image", file);
    form.append("lang", state.lang);
    form.append("gender", state.gender);
    form.append("attempt", String(nextAttempt));

    try {
      const res = await fetch("/api/screenshot", { method: "POST", body: form });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Screenshot scan failed");
      if (data.needs_retry) state.unidentifiedAttempts = nextAttempt;
      $("ocrTextInput").value = data.extracted_text || "";
      $("ocrResultBox").classList.remove("hidden");
      renderResult(data, "Screenshot OCR");
    } catch (err) {
      showStatus("Screenshot error: " + err.message, "error");
    } finally {
      $("scanImageBtn").disabled = false;
    }
  }

  // ---- Voice Note Input (Record or Upload) ----
  async function uploadVoiceInput(file, label = "Voice Note") {
    state.lastInputMode = "voice";
    showStatus("Transcribing voice note with Whisper & matching error...");
    const nextAttempt = state.unidentifiedAttempts + 1;
    const form = new FormData();
    form.append("audio", file);
    form.append("lang", state.lang);
    form.append("input_lang", $("spokenLang").value);
    form.append("gender", state.gender);
    form.append("attempt", String(nextAttempt));

    try {
      const res = await fetch("/api/voice-input", { method: "POST", body: form });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || "Voice note processing failed");
      if (data.needs_retry) state.unidentifiedAttempts = nextAttempt;
      $("voiceTranscriptInput").value = data.transcript || "";
      $("voiceTranscriptBox").classList.remove("hidden");
      renderResult(data, `${label}: "${data.transcript || ""}"`);
    } catch (err) {
      showStatus("Voice input error: " + err.message, "error");
    }
  }

  async function toggleRecording() {
    if (state.mediaRecorder && state.mediaRecorder.state === "recording") {
      state.mediaRecorder.stop();
      return;
    }
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      showStatus(
        "Microphone recording requires HTTPS or localhost. On a phone over Wi-Fi, upload a voice note file instead.",
        "error"
      );
      return;
    }
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      state.recordedChunks = [];
      const mr = new MediaRecorder(stream);
      state.mediaRecorder = mr;

      mr.ondataavailable = (e) => {
        if (e.data && e.data.size > 0) state.recordedChunks.push(e.data);
      };
      mr.onstop = () => {
        stream.getTracks().forEach((t) => t.stop());
        clearInterval(state.timerInterval);
        $("recordBtn").classList.remove("recording");
        $("recordTimer").classList.add("hidden");
        $("recordStatus").textContent = "Tap to record another voice note";
        const blob = new Blob(state.recordedChunks, { type: "audio/webm" });
        const file = new File([blob], "recorded-voice-note.webm", {
          type: "audio/webm",
        });
        uploadVoiceInput(file, "Recorded Voice");
      };

      mr.start();
      state.recordSeconds = 0;
      $("recordBtn").classList.add("recording");
      $("recordStatus").textContent = "Recording... tap red button to stop & match";
      $("recordTimer").textContent = "00:00";
      $("recordTimer").classList.remove("hidden");
      state.timerInterval = setInterval(() => {
        state.recordSeconds += 1;
        const m = String(Math.floor(state.recordSeconds / 60)).padStart(2, "0");
        const s = String(state.recordSeconds % 60).padStart(2, "0");
        $("recordTimer").textContent = `${m}:${s}`;
      }, 1000);
    } catch (err) {
      showStatus("Microphone permission denied: " + err.message, "error");
    }
  }

  // ---- Wire Events ----
  // Mode tabs
  document.querySelectorAll(".mode-tab").forEach((tab) => {
    tab.addEventListener("click", () => {
      const mode = tab.dataset.mode;
      document.querySelectorAll(".mode-tab").forEach((t) => {
        t.classList.toggle("active", t === tab);
        t.setAttribute("aria-selected", t === tab ? "true" : "false");
      });
      document.querySelectorAll(".mode-panel").forEach((p) => {
        p.classList.toggle("active", p.id === `panel-${mode}`);
      });
      showStatus("");
    });
  });

  // Language pills (live translate + regenerate MP3!)
  document.querySelectorAll(".lang-pill").forEach((pill) => {
    pill.addEventListener("click", () => {
      const newLang = pill.dataset.lang;
      if (newLang === state.lang) return;
      state.lang = newLang;
      document.querySelectorAll(".lang-pill").forEach((p) =>
        p.classList.toggle("active", p === pill)
      );
      updateGuideLang();
      loadDirectory();
      if (state.currentError) {
        loadErrorById(state.currentError.id);
      } else if (state.isEscalated) {
        refreshEscalationVoice($("autoPlayCheck").checked);
      }
    });
  });

  // Female voice only
  const genderBtn = $("genderToggle");
  if (genderBtn) {
    genderBtn.addEventListener("click", () => {
      state.gender = "female";
    });
  }

  // Text submit & Enter key
  $("findTextBtn").addEventListener("click", () =>
    matchTextQuery($("errorInput").value)
  );
  $("errorInput").addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      matchTextQuery($("errorInput").value);
    }
  });

  // Quick chips
  document.querySelectorAll(".quick-chips .chip").forEach((chip) => {
    chip.addEventListener("click", () => {
      $("errorInput").value = chip.dataset.query;
      matchTextQuery(chip.dataset.query);
    });
  });

  // Audio player controls
  $("vnPlayBtn").addEventListener("click", () => {
    if (!audioEl.src) return;
    if (audioEl.paused) {
      audioEl.play().catch(() => {});
    } else {
      audioEl.pause();
    }
  });
  audioEl.addEventListener("play", () => setPlayUI(true));
  audioEl.addEventListener("pause", () => setPlayUI(false));
  audioEl.addEventListener("ended", () => {
    setPlayUI(false);
    updateWaveProgress();
  });
  audioEl.addEventListener("timeupdate", updateWaveProgress);
  audioEl.addEventListener("loadedmetadata", updateWaveProgress);

  vnWave.addEventListener("click", (e) => {
    if (!audioEl.duration) return;
    const rect = vnWave.getBoundingClientRect();
    const ratio = Math.min(1, Math.max(0, (e.clientX - rect.left) / rect.width));
    audioEl.currentTime = ratio * audioEl.duration;
    updateWaveProgress();
  });

  $("vnSpeedBtn").addEventListener("click", () => {
    state.speedIndex = (state.speedIndex + 1) % SPEEDS.length;
    const spd = SPEEDS[state.speedIndex];
    audioEl.playbackRate = spd;
    $("vnSpeedBtn").textContent = `${spd}×`;
  });

  $("vnReplayBtn").addEventListener("click", () => {
    if (!audioEl.src) return;
    audioEl.currentTime = 0;
    audioEl.play().catch(() => {});
  });

  // Escalation audio player controls
  $("escPlayBtn").addEventListener("click", () => {
    if (!escAudioEl.src) return;
    if (escAudioEl.paused) {
      audioEl.pause();
      escAudioEl.play().catch(() => {});
    } else {
      escAudioEl.pause();
    }
  });
  escAudioEl.addEventListener("play", () => setEscPlayUI(true));
  escAudioEl.addEventListener("pause", () => setEscPlayUI(false));
  escAudioEl.addEventListener("ended", () => {
    setEscPlayUI(false);
    updateEscWaveProgress();
  });
  escAudioEl.addEventListener("timeupdate", updateEscWaveProgress);
  escAudioEl.addEventListener("loadedmetadata", updateEscWaveProgress);

  escWave.addEventListener("click", (e) => {
    if (!escAudioEl.duration) return;
    const rect = escWave.getBoundingClientRect();
    const ratio = Math.min(1, Math.max(0, (e.clientX - rect.left) / rect.width));
    escAudioEl.currentTime = ratio * escAudioEl.duration;
    updateEscWaveProgress();
  });

  $("escReplayBtn").addEventListener("click", () => {
    if (!escAudioEl.src) return;
    audioEl.pause();
    escAudioEl.currentTime = 0;
    escAudioEl.play().catch(() => {});
  });

  // Copy button
  $("copyBtn").addEventListener("click", async () => {
    if (!state.currentError) return;
    const txt = `${state.currentError.display_code}: ${state.currentError.title}\n\n${state.currentError.solution}`;
    try {
      await navigator.clipboard.writeText(txt);
      $("copyLabel").textContent = "Copied!";
      setTimeout(() => ($("copyLabel").textContent = "Copy"), 1500);
    } catch {
      $("copyLabel").textContent = "Failed";
    }
  });

  // Voice Input buttons
  $("recordBtn").addEventListener("click", toggleRecording);
  $("chooseAudioBtn").addEventListener("click", () => $("audioFileInput").click());
  $("audioFileInput").addEventListener("change", (e) => {
    if (e.target.files[0]) uploadVoiceInput(e.target.files[0], "Uploaded Audio");
  });
  $("rematchVoiceBtn").addEventListener("click", () =>
    matchTextQuery($("voiceTranscriptInput").value, "Voice Transcript")
  );

  // Audio drag & drop
  const audioDrop = $("audioDropZone");
  ["dragenter", "dragover"].forEach((ev) =>
    audioDrop.addEventListener(ev, (e) => {
      e.preventDefault();
      audioDrop.classList.add("dragover");
    })
  );
  ["dragleave", "drop"].forEach((ev) =>
    audioDrop.addEventListener(ev, (e) => {
      e.preventDefault();
      audioDrop.classList.remove("dragover");
    })
  );
  audioDrop.addEventListener("drop", (e) => {
    const file = e.dataTransfer.files[0];
    if (file) uploadVoiceInput(file, "Uploaded Audio");
  });

  // Screenshot buttons + drag & drop + Ctrl+V paste
  $("chooseImageBtn").addEventListener("click", () => $("imageFileInput").click());
  $("changeImageBtn").addEventListener("click", () => $("imageFileInput").click());
  $("scanImageBtn").addEventListener("click", () => {
    if (state.selectedImage) scanScreenshot(state.selectedImage);
  });
  $("imageFileInput").addEventListener("change", (e) => {
    if (e.target.files[0]) handleImageSelected(e.target.files[0]);
  });
  $("rematchOcrBtn").addEventListener("click", () =>
    matchTextQuery($("ocrTextInput").value, "Screenshot OCR")
  );

  const imgDrop = $("imageDropZone");
  ["dragenter", "dragover"].forEach((ev) =>
    imgDrop.addEventListener(ev, (e) => {
      e.preventDefault();
      imgDrop.classList.add("dragover");
    })
  );
  ["dragleave", "drop"].forEach((ev) =>
    imgDrop.addEventListener(ev, (e) => {
      e.preventDefault();
      imgDrop.classList.remove("dragover");
    })
  );
  imgDrop.addEventListener("drop", (e) => {
    const file = e.dataTransfer.files[0];
    if (file) handleImageSelected(file);
  });

  document.addEventListener("paste", (e) => {
    const items = (e.clipboardData && e.clipboardData.items) || [];
    for (const item of items) {
      if (item.type && item.type.startsWith("image/")) {
        const file = item.getAsFile();
        if (file) {
          document.querySelector('.mode-tab[data-mode="screenshot"]').click();
          handleImageSelected(file);
        }
        break;
      }
    }
  });

  // Directory filters (only if directory section is present)
  document.querySelectorAll(".cat-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.category = btn.dataset.cat;
      document.querySelectorAll(".cat-btn").forEach((b) =>
        b.classList.toggle("active", b === btn)
      );
      loadDirectory();
    });
  });

  const dirSearchEl = $("dirSearch");
  if (dirSearchEl) {
    let searchTimer = null;
    dirSearchEl.addEventListener("input", () => {
      clearTimeout(searchTimer);
      searchTimer = setTimeout(loadDirectory, 180);
    });
  }

  // Sync initial language pill from signed-in user preference
  document.querySelectorAll(".lang-pill").forEach((p) =>
    p.classList.toggle("active", p.dataset.lang === state.lang)
  );

  // Raise Token button -> log token & automatically open WhatsApp to assigned employee
  const raiseTokenBtn = $("raiseTokenBtn");
  if (raiseTokenBtn) {
    raiseTokenBtn.addEventListener("click", async () => {
      raiseTokenBtn.disabled = true;
      $("raiseTokenLabel").textContent = "Raising Token...";
      try {
        const res = await fetch("/api/raise-token", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            query: state.lastUnidentifiedQuery || "Unidentified error",
            mode: state.lastInputMode || "text",
            lang: state.lang,
          }),
        });
        const data = await res.json();
        if (!res.ok || !data.ok) {
          throw new Error(data.error || "Could not raise token.");
        }
        $("escStatusBadge").textContent = "Token Raised";
        $("escTicketBadge").textContent = `Token ${data.token_id}`;
        $("escTicketBadge").classList.remove("hidden");
        $("raiseTokenLabel").textContent = `Token ${data.token_id} Raised — Open WhatsApp`;
        raiseTokenBtn.disabled = false;

        $("tokenConfirmText").textContent =
          `Token ${data.token_id} raised for ${data.employee.name}! Tap Send in WhatsApp.`;
        $("waReopenLink").href = data.whatsapp_url;
        $("tokenConfirmBox").classList.remove("hidden");

        // Automatically open WhatsApp directly to the assigned team employee
        window.open(data.whatsapp_url, "_blank", "noopener");
      } catch (err) {
        showStatus("Token error: " + err.message, "error");
        raiseTokenBtn.disabled = false;
        $("raiseTokenLabel").textContent = "Raise Token";
      }
    });
  }

  // Logout button
  const logoutBtn = $("logoutBtn");
  if (logoutBtn) {
    logoutBtn.addEventListener("click", async () => {
      try {
        await fetch("/api/auth/logout", { method: "POST" });
      } finally {
        window.location.href = "/login";
      }
    });
  }

  // Initial load
  updateGuideLang();
  loadDirectory();
})();
