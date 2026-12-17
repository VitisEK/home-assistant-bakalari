const STRINGS = {
  cs: {
    titleTimetable: "Školní rozvrh",
    subtitleTimetable: "Klasický týdenní přehled po dnech a vyučovacích hodinách",
    titleGrades: "Školní známky",
    subtitleGrades: "Přehled předmětů, průměrů a jednotlivých známek",
    titleHomeworks: "Školní úkoly",
    subtitleHomeworks: "Seznam úkolů s plným zněním zadání pro vybrané dítě",
    titleMessages: "Školní zprávy",
    subtitleMessages: "Komens zprávy se seznamem a detailem vybrané zprávy",
    child: "Dítě",
    timetable: "Rozvrh",
    grades: "Známky",
    homeworks: "Úkoly",
    messages: "Zprávy",
    messagesAll: "Vše",
    messagesReceived: "Přijaté",
    messagesSent: "Odeslané",
    messagesNoticeboard: "Nástěnka",
    messagesUnreadNoticeboard: "Nepřečtená nástěnka",
    thisWeek: "Tento týden",
    nextWeek: "Příští týden",
    refresh: "Obnovit",
    loading: "Načítám data…",
    lastUpdated: "Poslední aktualizace",
    staleData: "Zobrazují se naposledy načtená data z Bakalářů.",
    noLessonsToday: "Žádné hodiny",
    cancelledLesson: "Zrušená hodina",
    homeworkSaving: "Ukládám stav úkolu…",
    homeworkSaveError: "Stav úkolu se nepodařilo uložit. Zkuste to znovu.",
    emptyTimetable: "Pro vybraný týden tu zatím nejsou žádné hodiny.",
    emptyGrades: "Zatím tu nejsou žádné načtené známky.",
    emptyHomeworks: "Zatím tu nejsou žádné načtené úkoly.",
    emptyMessages: "Zatím tu nejsou žádné načtené zprávy.",
    noData: "Nemáte k dispozici žádný účet Bakalářů. Přidejte účet v nastavení integrace nebo požádejte správce o přístup.",
    loadError: "Data se nepodařilo načíst.",
    dayTypeHoliday: "Volno",
    room: "Místnost",
    theme: "Téma",
    notice: "Poznámka",
    change: "Změna",
    sender: "Odesílatel",
    source: "Zdroj",
    sentDate: "Odesláno",
    messageType: "Typ zprávy",
    relevantName: "Týká se",
    recipientCount: "Počet příjemců",
    readState: "Přečteno",
    confirmedState: "Potvrzeno",
    dueDate: "Termín",
    assigned: "Zadáno",
    average: "Průměr",
    temporaryMark: "Dočasná známka",
    markCount: "Počet známek",
    markList: "Seznam známek",
    markDone: "Označit jako hotové",
    markUndone: "Vrátit mezi aktivní",
    latestMark: "Poslední známka",
    latestMarkDate: "Datum poslední známky",
    markDate: "Datum známky",
    edited: "Upraveno",
    weight: "Váha",
    confirmationState: "Potvrzení",
    subjectNote: "Poznámka k předmětu",
    teacher: "Učitel",
    class: "Třída",
    group: "Skupina",
    hour: "Hodina",
    content: "Zadání",
    messageText: "Obsah zprávy",
    attachments: "Přílohy",
    noAttachments: "Bez příloh",
    electronic: "Elektronicky",
    yes: "Ano",
    no: "Ne",
    actualHomeworks: "Aktivní úkoly",
    totalHomeworks: "Všechny úkoly",
    doneHomeworks: "Hotové",
    overdueHomeworks: "Po termínu",
    dueToday: "Na dnes",
    totalSubjects: "Předměty",
    subjectsWithAverage: "S průměrem",
    totalMarks: "Všechny známky",
    newMarks: "Nové známky",
    noGradeSubjectSelected: "Vyber předmět ze seznamu vlevo.",
    noHomeworkSelected: "Vyber úkol ze seznamu vlevo.",
    totalMessages: "Všechny zprávy",
    receivedMessages: "Přijaté",
    noticeboardMessages: "Nástěnka",
    sentMessages: "Odeslané",
    unreadReceived: "Nepřečtené přijaté",
    unreadNoticeboard: "Nepřečtená nástěnka",
    noMessageSelected: "Vyber zprávu ze seznamu vlevo.",
    statusOpen: "Aktivní",
    statusDone: "Hotové",
    statusClosed: "Uzavřené",
    statusOverdue: "Po termínu",
    statusToday: "Na dnes",
    statusUnread: "Nepřečtené",
    statusRead: "Přečtené",
    statusSent: "Odeslané",
    sourceReceived: "Přijaté",
    sourceNoticeboard: "Nástěnka",
    sourceSent: "Odeslané",
  },
  en: {
    titleTimetable: "School Timetable",
    subtitleTimetable: "Classic weekly grid grouped by days and lesson hours",
    titleGrades: "School Grades",
    subtitleGrades: "Overview of subjects, averages, and individual grades",
    titleHomeworks: "School Homeworks",
    subtitleHomeworks: "Homework list with the full assignment details for the selected child",
    titleMessages: "School Messages",
    subtitleMessages: "Komens messages with a list and detail of the selected message",
    child: "Child",
    timetable: "Timetable",
    grades: "Grades",
    homeworks: "Homeworks",
    messages: "Messages",
    messagesAll: "All",
    messagesReceived: "Received",
    messagesSent: "Sent",
    messagesNoticeboard: "Noticeboard",
    messagesUnreadNoticeboard: "Unread noticeboard",
    thisWeek: "This week",
    nextWeek: "Next week",
    refresh: "Refresh",
    loading: "Loading data…",
    lastUpdated: "Last updated",
    staleData: "Showing the last available data from Bakaláři.",
    noLessonsToday: "No lessons",
    cancelledLesson: "Cancelled lesson",
    homeworkSaving: "Saving homework status…",
    homeworkSaveError: "Could not save homework status. Try again.",
    emptyTimetable: "No lessons are available for the selected week yet.",
    emptyGrades: "No grades are available yet.",
    emptyHomeworks: "No homeworks are available yet.",
    emptyMessages: "No messages are available yet.",
    noData: "No Bakaláři account is available to you. Add an account in the integration settings or ask an administrator for access.",
    loadError: "Could not load the data.",
    dayTypeHoliday: "No lessons",
    room: "Room",
    theme: "Topic",
    notice: "Note",
    change: "Change",
    sender: "Sender",
    source: "Source",
    sentDate: "Sent",
    messageType: "Message type",
    relevantName: "Relevant to",
    recipientCount: "Recipient count",
    readState: "Read",
    confirmedState: "Confirmed",
    dueDate: "Due date",
    assigned: "Assigned",
    average: "Average",
    temporaryMark: "Temporary mark",
    markCount: "Mark count",
    markList: "Marks list",
    markDone: "Mark as done",
    markUndone: "Mark as open",
    latestMark: "Latest mark",
    latestMarkDate: "Latest mark date",
    markDate: "Mark date",
    edited: "Edited",
    weight: "Weight",
    confirmationState: "Confirmation",
    subjectNote: "Subject note",
    teacher: "Teacher",
    class: "Class",
    group: "Group",
    hour: "Lesson",
    content: "Assignment",
    messageText: "Message content",
    attachments: "Attachments",
    noAttachments: "No attachments",
    electronic: "Electronic",
    yes: "Yes",
    no: "No",
    actualHomeworks: "Open homeworks",
    totalHomeworks: "All homeworks",
    doneHomeworks: "Done",
    overdueHomeworks: "Overdue",
    dueToday: "Due today",
    totalSubjects: "Subjects",
    subjectsWithAverage: "With average",
    totalMarks: "All marks",
    newMarks: "New marks",
    noGradeSubjectSelected: "Select a subject from the list on the left.",
    noHomeworkSelected: "Select a homework from the list on the left.",
    totalMessages: "All messages",
    receivedMessages: "Received",
    noticeboardMessages: "Noticeboard",
    sentMessages: "Sent",
    unreadReceived: "Unread received",
    unreadNoticeboard: "Unread noticeboard",
    noMessageSelected: "Select a message from the list on the left.",
    statusOpen: "Open",
    statusDone: "Done",
    statusClosed: "Closed",
    statusOverdue: "Overdue",
    statusToday: "Due today",
    statusUnread: "Unread",
    statusRead: "Read",
    statusSent: "Sent",
    sourceReceived: "Received",
    sourceNoticeboard: "Noticeboard",
    sourceSent: "Sent",
  },
};

class BakalariPanel extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: "open" });
    this._hass = null;
    this._entries = [];
    this._selectedEntryId = null;
    this._selectedWeekOffset = 0;
    this._selectedView = "timetable";
    this._selectedGradeSubjectId = null;
    this._selectedHomeworkId = null;
    this._selectedMessageId = null;
    this._selectedMessageFilter = "all";
    this._loading = false;
    this._hasLoaded = false;
    this._savingHomework = null;
    this._homeworkError = null;
    this._error = "";

    this.shadowRoot.addEventListener("click", (event) => this._handleClick(event));
    this.shadowRoot.addEventListener("change", (event) => this._handleChange(event));
  }

  set hass(hass) {
    const hadHass = this._hass !== null;
    this._hass = hass;
    if (!hadHass) {
      this._render();
    }

    if (!this._hasLoaded && !this._error) {
      this._loadData();
    }
  }

  get _locale() {
    const language =
      this._hass?.locale?.language ||
      this._hass?.language ||
      navigator.language ||
      "en";
    return String(language).toLowerCase().startsWith("cs") ? "cs" : "en";
  }

  _t(key) {
    return STRINGS[this._locale][key] || STRINGS.en[key] || key;
  }

  async _loadData() {
    if (!this._hass || this._loading) {
      return;
    }

    this._loading = true;
    this._error = "";
    this._render();

    try {
      const payload = await this._hass.connection.sendMessagePromise({
        type: "bakalari/timetable_panel",
      });
      this._entries = Array.isArray(payload?.entries) ? payload.entries : [];
      this._hasLoaded = true;
      this._syncSelection();
    } catch (error) {
      if (error?.code === "unauthorized") {
        this._entries = [];
        this._syncSelection();
      }
      this._error = "loadError";
    } finally {
      this._loading = false;
      this._render();
    }
  }

  _syncSelection() {
    if (!this._selectedEntryId || !this._entries.some((entry) => entry.entry_id === this._selectedEntryId)) {
      this._selectedEntryId = this._entries[0]?.entry_id || null;
    }

    const entry = this._selectedEntry();
    const grades = Array.isArray(entry?.grades?.items) ? entry.grades.items : [];
    if (!grades.length) {
      this._selectedGradeSubjectId = null;
    } else if (
      !this._selectedGradeSubjectId ||
      !grades.some((subject) => String(subject.subject_id) === String(this._selectedGradeSubjectId))
    ) {
      this._selectedGradeSubjectId = String(grades[0].subject_id);
    }

    const homeworks = Array.isArray(entry?.homeworks?.items) ? entry.homeworks.items : [];
    if (!homeworks.length) {
      this._selectedHomeworkId = null;
    } else if (
      !this._selectedHomeworkId ||
      !homeworks.some((homework) => String(homework.id) === String(this._selectedHomeworkId))
    ) {
      this._selectedHomeworkId = String(homeworks[0].id);
    }

    const messages = this._filteredMessages(entry);
    if (!messages.length) {
      this._selectedMessageId = null;
    } else if (
      !this._selectedMessageId ||
      !messages.some((message) => String(message.uid) === String(this._selectedMessageId))
    ) {
      this._selectedMessageId = String(messages[0].uid);
    }
  }

  _handleClick(event) {
    const viewButton = event.target?.closest?.("[data-view]");
    if (viewButton) {
      this._selectedView = viewButton.dataset.view || "timetable";
      this._syncSelection();
      this._render();
      return;
    }

    const weekButton = event.target?.closest?.("[data-week-offset]");
    if (weekButton) {
      this._selectedWeekOffset = Number(weekButton.dataset.weekOffset);
      this._render();
      return;
    }

    const homeworkButton = event.target?.closest?.("[data-homework-id]");
    if (homeworkButton) {
      this._selectedHomeworkId = String(homeworkButton.dataset.homeworkId);
      this._render();
      return;
    }

    const gradeButton = event.target?.closest?.("[data-grade-subject-id]");
    if (gradeButton) {
      this._selectedGradeSubjectId = String(gradeButton.dataset.gradeSubjectId);
      this._render();
      return;
    }

    const messageButton = event.target?.closest?.("[data-message-id]");
    if (messageButton) {
      this._selectedMessageId = String(messageButton.dataset.messageId);
      this._render();
      return;
    }

    const homeworkToggleButton = event.target?.closest?.("[data-homework-toggle-id]");
    if (homeworkToggleButton) {
      this._toggleHomeworkDone(
        String(homeworkToggleButton.dataset.homeworkToggleId || ""),
        String(homeworkToggleButton.dataset.homeworkToggleDone || "") === "true"
      );
      return;
    }

    const messageFilterButton = event.target?.closest?.("[data-message-filter]");
    if (messageFilterButton) {
      this._selectedMessageFilter = String(messageFilterButton.dataset.messageFilter || "all");
      this._syncSelection();
      this._render();
      return;
    }

    const actionButton = event.target?.closest?.("[data-action]");
    if (actionButton?.dataset.action === "refresh" && !this._savingHomework) {
      this._loadData();
    }
  }

  _handleChange(event) {
    if (event.target?.name === "entry") {
      this._selectedEntryId = event.target.value;
      this._syncSelection();
      this._render();
    }
  }

  _selectedEntry() {
    return this._entries.find((entry) => entry.entry_id === this._selectedEntryId) || null;
  }

  _selectedWeek() {
    const entry = this._selectedEntry();
    if (!entry) {
      return null;
    }
    return (
      entry.weeks?.find((week) => Number(week.offset) === Number(this._selectedWeekOffset)) ||
      entry.weeks?.[0] ||
      null
    );
  }

  _selectedHomework(entry) {
    const items = Array.isArray(entry?.homeworks?.items) ? entry.homeworks.items : [];
    return items.find((homework) => String(homework.id) === String(this._selectedHomeworkId)) || items[0] || null;
  }

  _selectedGradeSubject(entry) {
    const items = Array.isArray(entry?.grades?.items) ? entry.grades.items : [];
    return items.find((subject) => String(subject.subject_id) === String(this._selectedGradeSubjectId)) || items[0] || null;
  }

  _selectedMessage(entry) {
    const items = this._filteredMessages(entry);
    return items.find((message) => String(message.uid) === String(this._selectedMessageId)) || items[0] || null;
  }

  _filteredMessages(entry) {
    const items = Array.isArray(entry?.messages?.items) ? entry.messages.items : [];
    switch (this._selectedMessageFilter) {
      case "received":
        return items.filter((message) => message.source === "received");
      case "sent":
        return items.filter((message) => message.source === "sent");
      case "noticeboard":
        return items.filter((message) => message.source === "noticeboard");
      case "unread_noticeboard":
        return items.filter((message) => message.source === "noticeboard" && !message.read);
      default:
        return items;
    }
  }

  _render() {
    // Replacing the markup must not send keyboard users back to the page start.
    const previousGrid = this.shadowRoot.getElementById("timetable-grid");
    const previousGridScroll = previousGrid?.scrollLeft;
    const focused = this.shadowRoot.activeElement;
    const focusKey = focused && Array.from(focused.attributes).find(
      ({ name }) => name === "id" || (name.startsWith("data-") && name !== "data-homework-toggle-done")
    );
    const entry = this._selectedEntry();
    const week = this._selectedWeek();
    const gradeSubject = this._selectedGradeSubject(entry);
    const homework = this._selectedHomework(entry);
    const message = this._selectedMessage(entry);
    const titleKey = {
      timetable: "titleTimetable",
      grades: "titleGrades",
      homeworks: "titleHomeworks",
      messages: "titleMessages",
    }[this._selectedView] || "titleTimetable";
    const subtitleKey = {
      timetable: "subtitleTimetable",
      grades: "subtitleGrades",
      homeworks: "subtitleHomeworks",
      messages: "subtitleMessages",
    }[this._selectedView] || "subtitleTimetable";

    this.shadowRoot.innerHTML = `
      <style>
        :host {
          color-scheme: light dark;
          --panel-bg: var(--primary-background-color, light-dark(#f5f6f7, #111));
          --card-bg: var(--card-background-color, light-dark(#fff, #202124));
          --card-bg-strong: var(--secondary-background-color, light-dark(#f0f2f4, #292b2e));
          --text-main: var(--primary-text-color, light-dark(#202124, #f1f3f4));
          --text-muted: var(--secondary-text-color, light-dark(#50565c, #bfc5cb));
          --card-border: var(--divider-color, light-dark(#d5d9de, #474b50));
          --grid-line: var(--card-border);
          --accent: var(--primary-color, light-dark(#096897, #66cafa));
          --accent-soft: color-mix(in srgb, var(--accent) 16%, var(--card-bg));
          --error-surface: color-mix(in srgb, var(--error-color, #db4437) 15%, var(--card-bg));
          --warning-surface: color-mix(in srgb, var(--warning-color, #ffa600) 16%, var(--card-bg));
          display: block;
          min-height: 100%;
          color: var(--text-main);
          background: var(--panel-bg);
        }

        * {
          box-sizing: border-box;
        }

        button,
        select {
          font: inherit;
        }

        .shell {
          padding: 24px;
          min-height: 100vh;
          background: var(--panel-bg);
          overflow-wrap: anywhere;
        }

        .hero {
          display: flex;
          flex-wrap: wrap;
          align-items: flex-start;
          justify-content: space-between;
          gap: 20px;
          margin-bottom: 20px;
        }

        .title {
          margin: 0;
          font-size: 30px;
          line-height: 1.1;
          font-weight: 700;
          letter-spacing: -0.03em;
        }

        .subtitle {
          margin: 8px 0 0;
          color: var(--text-muted);
          font-size: 15px;
          max-width: 720px;
        }

        .identity {
          margin-top: 12px;
          display: flex;
          flex-wrap: wrap;
          gap: 10px;
        }

        .pill,
        .meta-pill {
          padding: 8px 12px;
          border-radius: 999px;
          background: var(--card-bg);
          border: 1px solid var(--card-border);
          color: var(--text-muted);
          font-size: 13px;
          font-weight: 600;
        }

        .controls {
          display: flex;
          flex-wrap: wrap;
          justify-content: flex-end;
          gap: 12px;
          align-items: center;
        }

        .select-wrap {
          display: flex;
          align-items: center;
          gap: 8px;
          padding: 8px 12px;
          border-radius: 16px;
          background: var(--card-bg);
          border: 1px solid var(--card-border);
        }

        label {
          color: var(--text-muted);
          font-size: 13px;
          font-weight: 700;
          flex-shrink: 0;
        }

        select {
          border: none;
          background: transparent;
          color: var(--text-main);
          min-width: 220px;
          max-width: 100%;
        }

        .switch {
          display: inline-flex;
          flex-wrap: wrap;
          max-width: 100%;
          padding: 4px;
          border-radius: 999px;
          background: var(--card-bg);
          border: 1px solid var(--card-border);
        }

        .switch-button,
        .refresh-button {
          border: none;
          cursor: pointer;
          font: inherit;
        }

        :is(button, select, [tabindex]):focus-visible {
          outline: 2px solid var(--text-main);
          outline-offset: -2px;
        }

        button[aria-disabled="true"] {
          opacity: 0.65;
          cursor: wait;
        }

        .switch-button {
          min-height: 44px;
          padding: 10px 18px;
          border-radius: 999px;
          background: transparent;
          color: var(--text-muted);
          font-weight: 700;
        }

        .switch-button.active {
          background: var(--accent-soft);
          color: var(--text-main);
        }

        .refresh-button {
          padding: 11px 15px;
          border-radius: 14px;
          background: var(--card-bg);
          color: var(--text-main);
          border: 1px solid var(--card-border);
          font-weight: 700;
        }

        .grid-card,
        .summary-card,
        .homework-list-card,
        .homework-detail-card,
        .state,
        .empty-state {
          border-radius: var(--ha-card-border-radius, 12px);
          background: var(--card-bg);
          border: 1px solid var(--card-border);
        }

        .grid-card {
          overflow: auto;
        }

        .timetable-agenda {
          display: none;
        }

        .timetable-agenda.agenda-only {
          display: grid;
          gap: var(--ha-space-3, 12px);
        }

        .agenda-day {
          padding: var(--ha-space-4, 16px);
          border: 1px solid var(--card-border);
          border-radius: var(--ha-card-border-radius, 12px);
          background: var(--card-bg);
        }

        .agenda-day h2 {
          margin: 0;
          font-size: 1rem;
          font-weight: 700;
        }

        .agenda-note, .data-freshness {
          margin: var(--ha-space-2, 8px) 0 0;
          color: var(--text-muted);
        }

        .data-freshness {
          margin-block: 0 var(--ha-space-3, 12px);
        }

        .agenda-lessons {
          display: grid;
          gap: var(--ha-space-2, 8px);
          margin: var(--ha-space-3, 12px) 0 0;
          padding: 0;
          list-style: none;
        }

        .agenda-lesson {
          display: grid;
          grid-template-columns: minmax(0, 4em) minmax(0, 1fr);
          align-items: start;
          gap: var(--ha-space-2, 8px);
        }

        .agenda-time {
          padding-block: var(--ha-space-2, 8px);
          color: var(--text-muted);
          font-size: 0.875rem;
          font-variant-numeric: tabular-nums;
        }

        .agenda-time span {
          display: block;
        }

        .stale-notice {
          background: var(--warning-surface);
        }

        .grid {
          min-width: min-content;
          display: grid;
          grid-template-columns: 110px repeat(var(--hour-count, 8), minmax(118px, 1fr));
        }

        .corner,
        .hour-head,
        .day-head,
        .cell {
          border-right: 1px solid var(--grid-line);
          border-bottom: 1px solid var(--grid-line);
        }

        .corner {
          min-height: 84px;
          background: var(--card-bg-strong);
        }

        .hour-head {
          min-height: 84px;
          padding: 12px 10px;
          text-align: center;
          background: var(--card-bg-strong);
        }

        .hour-index {
          color: var(--text-main);
          font-size: 20px;
          font-weight: 800;
          line-height: 1;
        }

        .hour-time {
          margin-top: 6px;
          color: var(--text-muted);
          font-size: 12px;
          font-weight: 600;
        }

        .day-head {
          min-height: 118px;
          padding: 14px 12px;
          background: var(--card-bg-strong);
        }

        .day-short {
          color: var(--text-main);
          font-size: 26px;
          font-weight: 800;
          line-height: 1;
        }

        .day-label {
          margin-top: 6px;
          color: var(--text-muted);
          font-size: 14px;
          font-weight: 700;
        }

        .day-desc {
          margin-top: 8px;
          color: var(--text-muted);
          font-size: 12px;
          line-height: 1.35;
        }

        .cell {
          min-height: 118px;
          padding: 8px;
          background: var(--card-bg);
        }

        .cell.empty {
          background: var(--card-bg-strong);
        }

        .lesson-list {
          display: flex;
          flex-direction: column;
          gap: 8px;
          height: 100%;
        }

        .lesson {
          position: relative;
          min-height: 100%;
          padding: 12px 12px 10px;
          border-radius: 16px;
          border: 1px solid var(--card-border);
          background: color-mix(in srgb, hsl(var(--lesson-hue) 65% 50%) 14%, var(--card-bg));
          color: var(--text-main);
        }

        .lesson-room {
          position: absolute;
          top: 10px;
          right: 10px;
          font-size: 11px;
          font-weight: 800;
          opacity: 0.8;
        }

        .lesson-subject {
          font-size: 24px;
          font-weight: 800;
          line-height: 1;
          letter-spacing: -0.03em;
        }

        .lesson-teacher {
          margin-top: 6px;
          font-size: 14px;
          font-weight: 700;
          opacity: 0.84;
        }

        .lesson-extra {
          margin-top: 8px;
          font-size: 12px;
          line-height: 1.35;
          opacity: 0.88;
        }

        .summary-grid {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
          gap: 14px;
          margin-bottom: 18px;
        }

        .summary-card {
          padding: 18px 18px 16px;
        }

        .summary-label {
          color: var(--text-muted);
          font-size: 13px;
          font-weight: 700;
        }

        .summary-value {
          margin-top: 10px;
          font-size: 30px;
          line-height: 1;
          font-weight: 800;
          letter-spacing: -0.04em;
        }

        .homework-shell {
          display: grid;
          grid-template-columns: minmax(300px, 360px) minmax(0, 1fr);
          gap: 18px;
          align-items: start;
        }

        .homework-list-card {
          overflow: hidden;
        }

        .homework-list {
          display: flex;
          flex-direction: column;
          gap: 10px;
          max-height: 76vh;
          overflow: auto;
          padding: 14px;
        }

        .homework-item {
          width: 100%;
          text-align: left;
          cursor: pointer;
          border: 1px solid var(--card-border);
          background: var(--card-bg);
          border-radius: 20px;
          padding: 14px;
          transition: transform 0.14s ease, box-shadow 0.14s ease, border-color 0.14s ease;
        }

        .homework-item:hover {
          transform: translateY(-1px);
          border-color: var(--text-main);
        }

        .homework-item.active {
          border-color: var(--text-main);
          background: var(--accent-soft);
        }

        .homework-item-top {
          display: flex;
          align-items: flex-start;
          justify-content: space-between;
          gap: 10px;
        }

        .homework-subject {
          font-size: 18px;
          line-height: 1.1;
          font-weight: 800;
          letter-spacing: -0.03em;
        }

        .homework-preview {
          margin-top: 10px;
          color: var(--text-muted);
          font-size: 13px;
          line-height: 1.45;
        }

        .homework-meta {
          margin-top: 12px;
          display: flex;
          flex-wrap: wrap;
          gap: 8px;
        }

        .meta-pill {
          padding: 6px 10px;
          font-size: 12px;
          background: var(--accent-soft);
        }

        .status-chip {
          display: inline-flex;
          align-items: center;
          justify-content: center;
          padding: 7px 11px;
          border-radius: 999px;
          font-size: 12px;
          font-weight: 800;
          letter-spacing: 0.01em;
          white-space: nowrap;
        }

        .status-open {
          background: var(--accent-soft);
          color: var(--text-main);
        }

        .status-done,
        .status-closed {
          background: var(--card-bg-strong);
          color: var(--text-main);
        }

        .status-overdue {
          background: var(--error-surface);
          color: var(--text-main);
        }

        .status-today {
          background: var(--warning-surface);
          color: var(--text-main);
        }

        .status-unread {
          background: var(--accent-soft);
          color: var(--text-main);
        }

        .status-read {
          background: var(--card-bg-strong);
          color: var(--text-main);
        }

        .homework-detail-card {
          padding: 24px;
        }

        .detail-actions {
          margin-top: 18px;
          display: flex;
          flex-wrap: wrap;
          gap: 10px;
        }

        .action-button {
          border: none;
          cursor: pointer;
          font: inherit;
          padding: 12px 16px;
          border-radius: 14px;
          background: var(--accent-soft);
          color: var(--text-main);
          font-weight: 800;
        }

        .detail-top {
          display: flex;
          flex-wrap: wrap;
          align-items: flex-start;
          justify-content: space-between;
          gap: 14px;
        }

        .detail-title {
          margin: 0;
          font-size: 28px;
          line-height: 1.05;
          font-weight: 800;
          letter-spacing: -0.04em;
        }

        .detail-subtitle {
          margin-top: 8px;
          color: var(--text-muted);
          font-size: 15px;
          font-weight: 700;
        }

        .detail-grid {
          margin-top: 20px;
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
          gap: 12px;
        }

        .detail-field {
          padding: 14px;
          border-radius: 18px;
          background: var(--card-bg-strong);
          border: 1px solid var(--card-border);
        }

        .detail-label {
          color: var(--text-muted);
          font-size: 11px;
          font-weight: 800;
          letter-spacing: 0.08em;
          text-transform: uppercase;
        }

        .detail-value {
          margin-top: 8px;
          color: var(--text-main);
          font-size: 14px;
          line-height: 1.45;
          font-weight: 700;
        }

        .detail-section {
          margin-top: 22px;
        }

        .section-title {
          margin: 0 0 10px;
          font-size: 16px;
          line-height: 1.2;
          font-weight: 800;
          color: var(--text-main);
        }

        .detail-content,
        .detail-note {
          padding: 18px;
          border-radius: 20px;
          background: var(--card-bg-strong);
          border: 1px solid var(--card-border);
          font-size: 15px;
          line-height: 1.6;
          white-space: pre-wrap;
        }

        .attachment-list {
          display: flex;
          flex-wrap: wrap;
          gap: 10px;
        }

        .attachment-chip {
          padding: 12px 14px;
          border-radius: 18px;
          background: var(--card-bg);
          border: 1px solid var(--card-border);
          min-width: 180px;
        }

        .attachment-name {
          font-size: 13px;
          font-weight: 800;
          color: var(--text-main);
        }

        .attachment-meta {
          margin-top: 6px;
          font-size: 12px;
          color: var(--text-muted);
        }

        .mark-list {
          display: flex;
          flex-direction: column;
          gap: 12px;
        }

        .mark-entry {
          padding: 14px;
          border-radius: 18px;
          background: var(--card-bg);
          border: 1px solid var(--card-border);
        }

        .mark-entry-head {
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 12px;
        }

        .mark-entry-main {
          display: flex;
          align-items: center;
          gap: 12px;
          min-width: 0;
        }

        .mark-value {
          min-width: 42px;
          height: 42px;
          display: inline-flex;
          align-items: center;
          justify-content: center;
          border-radius: 14px;
          background: var(--accent-soft);
          color: var(--text-main);
          font-size: 20px;
          font-weight: 800;
          flex: 0 0 auto;
        }

        .mark-caption {
          font-size: 15px;
          line-height: 1.35;
          font-weight: 700;
          color: var(--text-main);
        }

        .mark-date {
          color: var(--text-muted);
          font-size: 12px;
          font-weight: 700;
          flex: 0 0 auto;
        }

        .mark-meta {
          margin-top: 12px;
          display: flex;
          flex-wrap: wrap;
          gap: 8px;
        }

        .state,
        .empty-state {
          padding: 34px 24px;
        }

        .state {
          color: var(--text-muted);
        }

        .error {
          color: var(--text-main);
          background: var(--error-surface);
        }

        @media (max-width: 1200px) {
          .homework-shell {
            grid-template-columns: 1fr;
          }

          .homework-list {
            max-height: none;
          }
        }

        @media (max-width: 900px) {
          .shell {
            padding: 16px;
          }

          .hero {
            flex-direction: column;
          }

          .controls {
            width: 100%;
            justify-content: stretch;
          }

          .select-wrap,
          .switch,
          .refresh-button {
            width: 100%;
          }

          .select-wrap select {
            flex: 1;
            min-width: 0;
          }

          .switch {
            justify-content: space-between;
          }

          .summary-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr));
          }
        }

        @media (max-width: 640px) {
          .grid-card {
            display: none;
          }

          .timetable-agenda {
            display: grid;
            gap: var(--ha-space-3, 12px);
          }

          .switch-button {
            flex: 1 1 auto;
            padding-inline: 12px;
          }

          .summary-grid {
            grid-template-columns: 1fr;
          }

          .detail-title {
            font-size: 24px;
          }
        }
      </style>
      <div class="shell">
        ${this._renderBody(entry, week, gradeSubject, homework, message, titleKey, subtitleKey)}
      </div>
    `;
    if (focusKey) {
      const replacement = Array.from(this.shadowRoot.querySelectorAll(`[${focusKey.name}]`)).find(
        (element) => element.getAttribute(focusKey.name) === focusKey.value
      );
      (replacement || this.shadowRoot.querySelector('[data-action="refresh"]'))?.focus({ preventScroll: true });
    }
    const grid = this.shadowRoot.getElementById("timetable-grid");
    if (grid && previousGrid?.dataset.entryId === grid.dataset.entryId &&
        previousGrid?.dataset.gridWeek === grid.dataset.gridWeek) {
      grid.scrollLeft = previousGridScroll;
    }
  }

  _renderBody(entry, week, gradeSubject, homework, message, titleKey, subtitleKey) {
    const refresh = `<button class="refresh-button" data-action="refresh" aria-disabled="${this._loading || Boolean(this._savingHomework)}">
      ${this._escapeHtml(this._t("refresh"))}
    </button>`;
    const loadStatus = this._loading
      ? `<p class="state" role="status">${this._escapeHtml(this._t("loading"))}</p>`
      : this._error
        ? `<p class="state error" role="alert">${this._escapeHtml(this._t(this._error))}</p>`
        : "";

    if (!entry) {
      return `
        <h1 class="title">${this._escapeHtml(this._t(titleKey))}</h1>
        ${loadStatus || `<p class="empty-state">${this._escapeHtml(this._t("noData"))}</p>`}
        ${refresh}
      `;
    }

    const entryOptions = (this._entries || [])
      .map(
        (item) => `
          <option value="${this._escapeHtml(item.entry_id)}" ${item.entry_id === this._selectedEntryId ? "selected" : ""}>
            ${this._escapeHtml(item.full_name || item.title || item.entry_id)}
          </option>
        `
      )
      .join("");

    const viewButtons = ["timetable", "grades", "homeworks", "messages"]
      .map(
        (view) => `
          <button
            class="switch-button ${this._selectedView === view ? "active" : ""}"
            data-view="${view}"
            aria-pressed="${this._selectedView === view}"
          >
            ${this._escapeHtml(this._t(view))}
          </button>
        `
      )
      .join("");

    const weekButtons = (entry.weeks || [])
      .map(
        (item) => `
          <button
            class="switch-button ${Number(item.offset) === Number(this._selectedWeekOffset) ? "active" : ""}"
            data-week-offset="${Number(item.offset)}"
            aria-pressed="${Number(item.offset) === Number(this._selectedWeekOffset)}"
          >
            ${this._escapeHtml(Number(item.offset) === 0 ? this._t("thisWeek") : this._t("nextWeek"))}
          </button>
        `
      )
      .join("");

    return `
      <section class="hero">
        <div>
          <h1 class="title">${this._escapeHtml(this._t(titleKey))}</h1>
          <p class="subtitle">${this._escapeHtml(this._t(subtitleKey))}</p>
          <div class="identity">
            <span class="pill">${this._escapeHtml(entry.full_name || entry.title || "")}</span>
            ${entry.class_abbrev ? `<span class="pill">${this._escapeHtml(entry.class_abbrev)}</span>` : ""}
            ${entry.school ? `<span class="pill">${this._escapeHtml(entry.school)}</span>` : ""}
          </div>
        </div>
        <div class="controls">
          <div class="select-wrap">
            <label for="entry-select">${this._escapeHtml(this._t("child"))}</label>
            <select id="entry-select" name="entry">
              ${entryOptions}
            </select>
          </div>
          <div class="switch">${viewButtons}</div>
          ${this._selectedView === "timetable" ? `<div class="switch">${weekButtons}</div>` : ""}
          ${refresh}
        </div>
      </section>
      ${loadStatus}
      ${this._renderDataFreshness(entry)}
      ${
        this._selectedView === "grades"
          ? this._renderGrades(entry, gradeSubject)
          : this._selectedView === "homeworks"
          ? this._renderHomeworks(entry, homework)
          : this._selectedView === "messages"
            ? this._renderMessages(entry, message)
            : this._renderTimetable(week)
      }
    `;
  }

  _renderDataFreshness(entry) {
    const updated = entry.last_updated && new Date(entry.last_updated);
    const isStale = Boolean(this._error) || entry.last_update_success === false;
    const stamp = updated && Number.isFinite(updated.getTime())
      ? `<span>${this._escapeHtml(this._t("lastUpdated"))} <time datetime="${updated.toISOString()}">${this._escapeHtml(new Intl.DateTimeFormat(this._locale === "cs" ? "cs-CZ" : "en-US", { dateStyle: "medium", timeStyle: "short" }).format(updated))}</time></span>`
      : "";

    if (isStale) {
      return `<p class="state stale-notice" role="status">${this._escapeHtml(this._t("staleData"))} ${stamp}</p>`;
    }
    return stamp ? `<p class="data-freshness">${stamp}</p>` : "";
  }

  _renderTimetable(week) {
    const hours = Array.isArray(week?.hours) ? week.hours : [];
    const days = Array.isArray(week?.days) ? week.days : [];
    if (!days.length || (!hours.length && !days.some((day) => day.lessons?.length || day.day_description))) {
      return `<div class="empty-state">${this._escapeHtml(this._t("emptyTimetable"))}</div>`;
    }

    return `${hours.length ? this._renderGrid(hours, days) : ""}${this._renderAgenda(hours, days)}`;
  }

  _renderAgenda(hours, days) {
    const hourById = new Map(hours.map((hour) => [Number(hour.id), hour]));
    const dayFormatter = new Intl.DateTimeFormat(this._locale === "cs" ? "cs-CZ" : "en-US", {
      weekday: "long", day: "numeric", month: "long", timeZone: "UTC",
    });
    const rows = days.map((day) => {
      const date = new Date(day.date);
      const heading = Number.isFinite(date.getTime())
        ? dayFormatter.format(date)
        : [day.day_short, day.day_label].filter(Boolean).join(" ");
      const lessons = (day.lessons || []).map((lesson) => {
        const hour = hourById.get(Number(lesson.hour_id));
        const start = hour?.begin_time || lesson.start?.slice(11, 16);
        const end = hour?.end_time || lesson.end?.slice(11, 16);
        return `<li class="agenda-lesson">
          <div class="agenda-time">
            ${start ? `<span>${this._escapeHtml(start)}</span>` : ""}
            ${end ? `<span>${this._escapeHtml(end)}</span>` : ""}
          </div>
          ${this._renderLesson(lesson)}
        </li>`;
      }).join("");
      const note = day.day_description || (!lessons && this._t("noLessonsToday"));
      return `<section class="agenda-day">
        <h2>${this._escapeHtml(heading)}</h2>
        ${note ? `<p class="agenda-note">${this._escapeHtml(note)}</p>` : ""}
        ${lessons ? `<ol class="agenda-lessons" role="list">${lessons}</ol>` : ""}
      </section>`;
    }).join("");

    return `<section class="timetable-agenda ${hours.length ? "" : "agenda-only"}" aria-label="${this._escapeHtml(this._t("timetable"))}">${rows}</section>`;
  }

  _renderGrid(hours, days) {
    const header = hours
      .map(
        (hour) => `
          <div class="hour-head">
            <div class="hour-index">${this._escapeHtml(String(hour.caption || ""))}</div>
            <div class="hour-time">${this._escapeHtml(`${hour.begin_time || ""} - ${hour.end_time || ""}`)}</div>
          </div>
        `
      )
      .join("");

    const rows = days
      .map((day) => {
        const cells = hours
          .map((hour) => {
            const lessons = (day.lessons || []).filter(
              (lesson) => Number(lesson.hour_id) === Number(hour.id)
            );
            if (!lessons.length) {
              return `<div class="cell empty"></div>`;
            }
            return `
              <div class="cell">
                <div class="lesson-list">
                  ${lessons.map((lesson) => this._renderLesson(lesson)).join("")}
                </div>
              </div>
            `;
          })
          .join("");

        return `
          <div class="day-head">
            <div class="day-short">${this._escapeHtml(day.day_short || "")}</div>
            <div class="day-label">${this._escapeHtml(day.day_label || "")}</div>
            ${day.day_description ? `<div class="day-desc">${this._escapeHtml(day.day_description)}</div>` : ""}
          </div>
          ${cells}
        `;
      })
      .join("");

    return `
      <section id="timetable-grid" class="grid-card" tabindex="0"
        data-entry-id="${this._escapeHtml(this._selectedEntryId)}" data-grid-week="${this._selectedWeekOffset}"
        aria-label="${this._escapeHtml(this._t("timetable"))}">
        <div class="grid" style="--hour-count:${hours.length}">
          <div class="corner"></div>
          ${header}
          ${rows}
        </div>
      </section>
    `;
  }

  _renderLesson(lesson) {
    const style = this._lessonStyle(lesson);
    const subject = lesson.subject_abbrev || lesson.subject || "";
    const teacher = lesson.teacher_abbrev || lesson.teacher || "";
    const meta = [];
    if (lesson.change_label) {
      meta.push(`${this._t("change")}: ${lesson.change_label}`);
    } else if (lesson.is_canceled) {
      meta.push(this._t("cancelledLesson"));
    }
    if (lesson.theme) {
      meta.push(`${this._t("theme")}: ${lesson.theme}`);
    }
    if (lesson.notice) {
      meta.push(`${this._t("notice")}: ${lesson.notice}`);
    }

    return `
      <article class="lesson" style="${style}">
        ${lesson.room ? `<div class="lesson-room">${this._escapeHtml(lesson.room)}</div>` : ""}
        <div class="lesson-subject">${this._escapeHtml(subject)}</div>
        <div class="lesson-teacher">${this._escapeHtml(teacher)}</div>
        ${meta.length ? `<div class="lesson-extra">${this._escapeHtml(meta.join(" • "))}</div>` : ""}
      </article>
    `;
  }

  _renderHomeworks(entry, selectedHomework) {
    const summary = entry?.homeworks?.summary || {};
    const items = Array.isArray(entry?.homeworks?.items) ? entry.homeworks.items : [];

    const summaryCards = [
      ["actualHomeworks", summary.actual_homeworks],
      ["totalHomeworks", summary.total_homeworks],
      ["doneHomeworks", summary.done_homeworks],
      ["overdueHomeworks", summary.overdue_homeworks],
    ]
      .map(
        ([labelKey, value]) => `
          <div class="summary-card">
            <div class="summary-label">${this._escapeHtml(this._t(labelKey))}</div>
            <div class="summary-value">${this._escapeHtml(String(value ?? 0))}</div>
          </div>
        `
      )
      .join("");

    if (!items.length) {
      return `
        <section class="summary-grid">
          ${summaryCards}
        </section>
        <div class="empty-state">${this._escapeHtml(this._t("emptyHomeworks"))}</div>
      `;
    }

    return `
      <section class="summary-grid">
        ${summaryCards}
      </section>
      <section class="homework-shell">
        <div class="homework-list-card">
          <div class="homework-list">
            ${items.map((homework) => this._renderHomeworkItem(homework)).join("")}
          </div>
        </div>
        <div class="homework-detail-card">
          ${selectedHomework ? this._renderHomeworkDetail(selectedHomework, entry.can_write) : this._renderNoHomeworkSelected()}
        </div>
      </section>
    `;
  }

  _renderHomeworkItem(homework) {
    const status = this._homeworkStatus(homework);
    const isActive = String(homework.id) === String(this._selectedHomeworkId);
    const meta = [];

    if (homework.date_end) {
      meta.push(`${this._t("dueDate")}: ${this._formatDate(homework.date_end)}`);
    }
    if (homework.teacher_abbrev || homework.teacher) {
      meta.push(homework.teacher_abbrev || homework.teacher);
    }
    if (homework.hour !== null && homework.hour !== undefined) {
      meta.push(`${this._t("hour")} ${homework.hour}`);
    }

    return `
      <button class="homework-item ${isActive ? "active" : ""}" aria-pressed="${isActive}" data-homework-id="${this._escapeHtml(String(homework.id || ""))}">
        <div class="homework-item-top">
          <div class="homework-subject">${this._escapeHtml(homework.subject || homework.subject_abbrev || "Úkol")}</div>
          <span class="status-chip ${status.className}">${this._escapeHtml(status.label)}</span>
        </div>
        <div class="homework-preview">${this._escapeHtml(homework.content_preview || "")}</div>
        ${meta.length ? `<div class="homework-meta">${meta.map((item) => `<span class="meta-pill">${this._escapeHtml(item)}</span>`).join("")}</div>` : ""}
      </button>
    `;
  }

  _renderHomeworkDetail(homework, canWrite) {
    const status = this._homeworkStatus(homework);
    const attachmentList = Array.isArray(homework.attachments) ? homework.attachments : [];
    const detailFields = [
      ["dueDate", this._formatDate(homework.date_end)],
      ["assigned", this._formatDate(homework.date_start)],
      ["teacher", homework.teacher || homework.teacher_abbrev || ""],
      ["class", homework.class_abbrev || ""],
      ["group", homework.group || ""],
      ["hour", homework.hour !== null && homework.hour !== undefined ? String(homework.hour) : ""],
      ["electronic", this._formatBoolean(homework.electronic)],
    ]
      .filter(([, value]) => value)
      .map(
        ([labelKey, value]) => `
          <div class="detail-field">
            <div class="detail-label">${this._escapeHtml(this._t(labelKey))}</div>
            <div class="detail-value">${this._escapeHtml(value)}</div>
          </div>
        `
      )
      .join("");

    return `
      <div class="detail-top">
        <div>
          <h2 class="detail-title">${this._escapeHtml(homework.subject || homework.subject_abbrev || "Úkol")}</h2>
          <div class="detail-subtitle">${this._escapeHtml(homework.teacher || homework.teacher_abbrev || "")}</div>
        </div>
        <span class="status-chip ${status.className}">${this._escapeHtml(status.label)}</span>
      </div>

      ${
        canWrite && !homework.closed
          ? `<div class="detail-actions">
              <button
                class="action-button"
                data-homework-toggle-id="${this._escapeHtml(String(homework.id || ""))}"
                aria-disabled="${Boolean(this._savingHomework) || this._loading}"
                data-homework-toggle-done="${homework.done ? "false" : "true"}"
              >
                ${this._escapeHtml(this._t(homework.done ? "markUndone" : "markDone"))}
              </button>
            </div>
            ${this._savingHomework?.entryId === this._selectedEntryId && this._savingHomework?.homeworkId === String(homework.id)
              ? `<p role="status">${this._escapeHtml(this._t("homeworkSaving"))}</p>`
              : ""}
            ${this._homeworkError?.entryId === this._selectedEntryId && this._homeworkError?.homeworkId === String(homework.id)
              ? `<p class="state error" role="alert">${this._escapeHtml(this._t("homeworkSaveError"))}</p>`
              : ""}`
          : ""
      }

      ${detailFields ? `<section class="detail-grid">${detailFields}</section>` : ""}

      <section class="detail-section">
        <h3 class="section-title">${this._escapeHtml(this._t("content"))}</h3>
        <div class="detail-content">${this._escapeHtml(homework.content || homework.content_preview || "")}</div>
      </section>

      ${homework.notice ? `
        <section class="detail-section">
          <h3 class="section-title">${this._escapeHtml(this._t("notice"))}</h3>
          <div class="detail-note">${this._escapeHtml(homework.notice)}</div>
        </section>
      ` : ""}

      <section class="detail-section">
        <h3 class="section-title">${this._escapeHtml(this._t("attachments"))}</h3>
        ${
          attachmentList.length
            ? `<div class="attachment-list">${attachmentList.map((attachment) => this._renderAttachment(attachment)).join("")}</div>`
            : `<div class="detail-note">${this._escapeHtml(this._t("noAttachments"))}</div>`
        }
      </section>
    `;
  }

  _renderAttachment(attachment) {
    const meta = [attachment.type, this._formatBytes(attachment.size)].filter(Boolean).join(" • ");
    return `
      <div class="attachment-chip">
        <div class="attachment-name">${this._escapeHtml(attachment.name || "Soubor")}</div>
        ${meta ? `<div class="attachment-meta">${this._escapeHtml(meta)}</div>` : ""}
      </div>
    `;
  }

  _renderNoHomeworkSelected() {
    return `<div class="empty-state">${this._escapeHtml(this._t("noHomeworkSelected"))}</div>`;
  }

  async _toggleHomeworkDone(homeworkId, done) {
    if (!this._hass || !homeworkId || !this._selectedEntryId || this._savingHomework || this._loading) {
      return;
    }

    const entryId = this._selectedEntryId;
    this._savingHomework = { entryId, homeworkId };
    this._homeworkError = null;
    this._render();
    try {
      await this._hass.callService("bakalari", "set_homework_done", {
        entry_id: entryId,
        homework_id: homeworkId,
        done,
      });
      await this._loadData();
    } catch {
      this._homeworkError = { entryId, homeworkId };
    } finally {
      this._savingHomework = null;
      this._render();
    }
  }

  _renderGrades(entry, selectedSubject) {
    const summary = entry?.grades?.summary || {};
    const items = Array.isArray(entry?.grades?.items) ? entry.grades.items : [];

    const summaryCards = [
      ["totalSubjects", summary.total_subjects],
      ["subjectsWithAverage", summary.subjects_with_average],
      ["totalMarks", summary.total_marks],
      ["newMarks", summary.new_marks],
    ]
      .map(
        ([labelKey, value]) => `
          <div class="summary-card">
            <div class="summary-label">${this._escapeHtml(this._t(labelKey))}</div>
            <div class="summary-value">${this._escapeHtml(String(value ?? 0))}</div>
          </div>
        `
      )
      .join("");

    if (!items.length) {
      return `
        <section class="summary-grid">
          ${summaryCards}
        </section>
        <div class="empty-state">${this._escapeHtml(this._t("emptyGrades"))}</div>
      `;
    }

    return `
      <section class="summary-grid">
        ${summaryCards}
      </section>
      <section class="homework-shell">
        <div class="homework-list-card">
          <div class="homework-list">
            ${items.map((subject) => this._renderGradeSubjectItem(subject)).join("")}
          </div>
        </div>
        <div class="homework-detail-card">
          ${selectedSubject ? this._renderGradeSubjectDetail(selectedSubject) : this._renderNoGradeSubjectSelected()}
        </div>
      </section>
    `;
  }

  _renderGradeSubjectItem(subject) {
    const isActive = String(subject.subject_id) === String(this._selectedGradeSubjectId);
    const meta = [];

    if (subject.average_text) {
      meta.push(`${this._t("average")}: ${subject.average_text}`);
    }
    if (subject.temporary_mark) {
      meta.push(`${this._t("temporaryMark")}: ${subject.temporary_mark}`);
    }
    if (subject.latest_mark) {
      meta.push(`${this._t("latestMark")}: ${subject.latest_mark}`);
    }
    meta.push(`${this._t("markCount")}: ${subject.mark_count ?? 0}`);

    return `
      <button class="homework-item ${isActive ? "active" : ""}" aria-pressed="${isActive}" data-grade-subject-id="${this._escapeHtml(String(subject.subject_id || ""))}">
        <div class="homework-item-top">
          <div class="homework-subject">${this._escapeHtml(subject.name || subject.abbrev || "Předmět")}</div>
          ${subject.average_text ? `<span class="status-chip status-open">${this._escapeHtml(subject.average_text)}</span>` : ""}
        </div>
        <div class="homework-preview">${this._escapeHtml(subject.teacher_name || subject.teacher_abbrev || "")}</div>
        <div class="homework-meta">${meta.map((item) => `<span class="meta-pill">${this._escapeHtml(item)}</span>`).join("")}</div>
      </button>
    `;
  }

  _renderGradeSubjectDetail(subject) {
    const marks = Array.isArray(subject.marks) ? subject.marks : [];
    const detailFields = [
      ["teacher", subject.teacher_name || subject.teacher_abbrev || ""],
      ["average", subject.average_text || ""],
      ["temporaryMark", subject.temporary_mark || ""],
      ["markCount", subject.mark_count !== null && subject.mark_count !== undefined ? String(subject.mark_count) : ""],
      ["latestMark", subject.latest_mark || ""],
      ["latestMarkDate", this._formatDate(subject.latest_mark_date)],
    ]
      .filter(([, value]) => value)
      .map(
        ([labelKey, value]) => `
          <div class="detail-field">
            <div class="detail-label">${this._escapeHtml(this._t(labelKey))}</div>
            <div class="detail-value">${this._escapeHtml(value)}</div>
          </div>
        `
      )
      .join("");

    return `
      <div class="detail-top">
        <div>
          <h2 class="detail-title">${this._escapeHtml(subject.name || subject.abbrev || "Předmět")}</h2>
          <div class="detail-subtitle">${this._escapeHtml(subject.teacher_name || subject.teacher_abbrev || "")}</div>
        </div>
        ${subject.average_text ? `<span class="status-chip status-open">${this._escapeHtml(subject.average_text)}</span>` : ""}
      </div>

      ${detailFields ? `<section class="detail-grid">${detailFields}</section>` : ""}

      ${subject.subject_note ? `
        <section class="detail-section">
          <h3 class="section-title">${this._escapeHtml(this._t("subjectNote"))}</h3>
          <div class="detail-note">${this._escapeHtml(subject.subject_note)}</div>
        </section>
      ` : ""}

      ${subject.temporary_mark_note ? `
        <section class="detail-section">
          <h3 class="section-title">${this._escapeHtml(this._t("temporaryMark"))}</h3>
          <div class="detail-note">${this._escapeHtml(subject.temporary_mark_note)}</div>
        </section>
      ` : ""}

      <section class="detail-section">
        <h3 class="section-title">${this._escapeHtml(this._t("markList"))}</h3>
        ${
          marks.length
            ? `<div class="mark-list">${marks.map((mark) => this._renderMarkEntry(mark)).join("")}</div>`
            : `<div class="detail-note">${this._escapeHtml(this._t("emptyGrades"))}</div>`
        }
      </section>
    `;
  }

  _renderMarkEntry(mark) {
    const meta = [];
    if (mark.weight !== null && mark.weight !== undefined) {
      meta.push(`${this._t("weight")}: ${mark.weight}`);
    }
    if (mark.type_note) {
      meta.push(mark.type_note);
    }
    if (mark.confirmation_state) {
      meta.push(`${this._t("confirmationState")}: ${mark.confirmation_state}`);
    }
    if (mark.points) {
      meta.push(mark.max_points ? `${mark.points}/${mark.max_points}` : String(mark.points));
    }

    return `
      <div class="mark-entry">
        <div class="mark-entry-head">
          <div class="mark-entry-main">
            <div class="mark-value">${this._escapeHtml(mark.mark || "")}</div>
            <div class="mark-caption">${this._escapeHtml(mark.caption || mark.theme || "")}</div>
          </div>
          <div class="mark-date">${this._escapeHtml(this._formatDate(mark.date))}</div>
        </div>
        ${meta.length ? `<div class="mark-meta">${meta.map((item) => `<span class="meta-pill">${this._escapeHtml(item)}</span>`).join("")}</div>` : ""}
      </div>
    `;
  }

  _renderNoGradeSubjectSelected() {
    return `<div class="empty-state">${this._escapeHtml(this._t("noGradeSubjectSelected"))}</div>`;
  }

  _renderMessages(entry, selectedMessage) {
    const summary = entry?.messages?.summary || {};
    const items = this._filteredMessages(entry);
    const messageFilters = this._messageFilters(summary);

    const summaryCards = [
      ["totalMessages", summary.total_messages],
      ["unreadReceived", summary.unread_received],
      ["unreadNoticeboard", summary.unread_noticeboard],
      ["sentMessages", summary.sent_messages],
    ]
      .map(
        ([labelKey, value]) => `
          <div class="summary-card">
            <div class="summary-label">${this._escapeHtml(this._t(labelKey))}</div>
            <div class="summary-value">${this._escapeHtml(String(value ?? 0))}</div>
          </div>
        `
      )
      .join("");

    if (!items.length) {
      return `
        <section class="summary-grid">
          ${summaryCards}
        </section>
        <div class="empty-state">${this._escapeHtml(this._t("emptyMessages"))}</div>
      `;
    }

    return `
      <section class="summary-grid">
        ${summaryCards}
      </section>
      <div class="switch" style="margin-bottom: 18px; flex-wrap: wrap;">
        ${messageFilters}
      </div>
      <section class="homework-shell">
        <div class="homework-list-card">
          <div class="homework-list">
            ${items.map((message) => this._renderMessageItem(message)).join("")}
          </div>
        </div>
        <div class="homework-detail-card">
          ${selectedMessage ? this._renderMessageDetail(selectedMessage) : this._renderNoMessageSelected()}
        </div>
      </section>
    `;
  }

  _renderMessageItem(message) {
    const status = this._messageStatus(message);
    const isActive = String(message.uid) === String(this._selectedMessageId);
    const meta = [
      this._messageSourceLabel(message.source),
      message.sender || "",
      this._formatDate(message.sent_date),
    ].filter(Boolean);

    return `
      <button class="homework-item ${isActive ? "active" : ""}" aria-pressed="${isActive}" data-message-id="${this._escapeHtml(String(message.uid || ""))}">
        <div class="homework-item-top">
          <div class="homework-subject">${this._escapeHtml(message.title || "Zpráva")}</div>
          <span class="status-chip ${status.className}">${this._escapeHtml(status.label)}</span>
        </div>
        <div class="homework-preview">${this._escapeHtml(message.text_preview || "")}</div>
        ${meta.length ? `<div class="homework-meta">${meta.map((item) => `<span class="meta-pill">${this._escapeHtml(item)}</span>`).join("")}</div>` : ""}
      </button>
    `;
  }

  _renderMessageDetail(message) {
    const status = this._messageStatus(message);
    const attachmentList = Array.isArray(message.attachments) ? message.attachments : [];
    const detailFields = [
      ["source", this._messageSourceLabel(message.source)],
      ["sentDate", this._formatDate(message.sent_date)],
      ["sender", message.sender || ""],
      ["relevantName", message.relevant_name || ""],
      ["messageType", message.type || ""],
      ["recipientCount", message.recipient_count ? String(message.recipient_count) : ""],
      ["readState", this._formatBoolean(message.read)],
      ["confirmedState", this._formatBoolean(message.confirmed)],
    ]
      .filter(([, value]) => value)
      .map(
        ([labelKey, value]) => `
          <div class="detail-field">
            <div class="detail-label">${this._escapeHtml(this._t(labelKey))}</div>
            <div class="detail-value">${this._escapeHtml(value)}</div>
          </div>
        `
      )
      .join("");

    return `
      <div class="detail-top">
        <div>
          <h2 class="detail-title">${this._escapeHtml(message.title || "Zpráva")}</h2>
          <div class="detail-subtitle">${this._escapeHtml(message.sender || this._messageSourceLabel(message.source))}</div>
        </div>
        <span class="status-chip ${status.className}">${this._escapeHtml(status.label)}</span>
      </div>

      ${detailFields ? `<section class="detail-grid">${detailFields}</section>` : ""}

      <section class="detail-section">
        <h3 class="section-title">${this._escapeHtml(this._t("messageText"))}</h3>
        <div class="detail-content">${this._escapeHtml(message.text || message.text_preview || "")}</div>
      </section>

      <section class="detail-section">
        <h3 class="section-title">${this._escapeHtml(this._t("attachments"))}</h3>
        ${
          attachmentList.length
            ? `<div class="attachment-list">${attachmentList.map((attachment) => this._renderAttachment(attachment)).join("")}</div>`
            : `<div class="detail-note">${this._escapeHtml(this._t("noAttachments"))}</div>`
        }
      </section>
    `;
  }

  _renderNoMessageSelected() {
    return `<div class="empty-state">${this._escapeHtml(this._t("noMessageSelected"))}</div>`;
  }

  _homeworkStatus(homework) {
    if (homework.closed) {
      return { label: this._t("statusClosed"), className: "status-closed" };
    }
    if (homework.done) {
      return { label: this._t("statusDone"), className: "status-done" };
    }
    if (homework.is_overdue) {
      return { label: this._t("statusOverdue"), className: "status-overdue" };
    }
    if (homework.is_due_today) {
      return { label: this._t("statusToday"), className: "status-today" };
    }
    return { label: this._t("statusOpen"), className: "status-open" };
  }

  _messageStatus(message) {
    if (message.source === "sent") {
      return { label: this._t("statusSent"), className: "status-read" };
    }
    if (message.read) {
      return { label: this._t("statusRead"), className: "status-read" };
    }
    return { label: this._t("statusUnread"), className: "status-unread" };
  }

  _messageSourceLabel(source) {
    const key = {
      received: "sourceReceived",
      noticeboard: "sourceNoticeboard",
      sent: "sourceSent",
    }[source];
    return key ? this._t(key) : source || "";
  }

  _messageFilters(summary) {
    const filters = [
      ["all", "messagesAll", summary.total_messages],
      ["received", "messagesReceived", summary.received_messages],
      ["sent", "messagesSent", summary.sent_messages],
      ["noticeboard", "messagesNoticeboard", summary.noticeboard_messages],
      ["unread_noticeboard", "messagesUnreadNoticeboard", summary.unread_noticeboard],
    ];

    return filters
      .map(
        ([value, labelKey, count]) => `
          <button
            class="switch-button ${this._selectedMessageFilter === value ? "active" : ""}"
            data-message-filter="${value}"
            aria-pressed="${this._selectedMessageFilter === value}"
          >
            ${this._escapeHtml(`${this._t(labelKey)} (${count ?? 0})`)}
          </button>
        `
      )
      .join("");
  }

  _lessonStyle(lesson) {
    if (lesson.is_canceled || lesson.change_label === "Školní akce") {
      return "--lesson-hue: 95";
    }

    const seed = String(lesson.subject_abbrev || lesson.subject || "lesson");
    let hash = 0;
    for (let index = 0; index < seed.length; index += 1) {
      hash = (hash << 5) - hash + seed.charCodeAt(index);
      hash |= 0;
    }
    const hue = Math.abs(hash) % 360;
    return `--lesson-hue: ${hue}`;
  }

  _formatDate(value) {
    if (!value) {
      return "";
    }

    const parsed = new Date(value);
    if (Number.isNaN(parsed.getTime())) {
      return value;
    }

    const hasTime = parsed.getHours() !== 0 || parsed.getMinutes() !== 0;
    const formatter = new Intl.DateTimeFormat(this._locale === "cs" ? "cs-CZ" : "en-US", {
      day: "numeric",
      month: "numeric",
      year: "numeric",
      ...(hasTime ? { hour: "2-digit", minute: "2-digit" } : {}),
    });
    return formatter.format(parsed);
  }

  _formatBoolean(value) {
    return value ? this._t("yes") : this._t("no");
  }

  _formatBytes(value) {
    if (value === null || value === undefined || Number.isNaN(Number(value))) {
      return "";
    }

    const units = ["B", "KB", "MB", "GB"];
    let size = Number(value);
    let unitIndex = 0;
    while (size >= 1024 && unitIndex < units.length - 1) {
      size /= 1024;
      unitIndex += 1;
    }

    const rounded = size >= 10 || unitIndex === 0 ? Math.round(size) : size.toFixed(1);
    return `${rounded} ${units[unitIndex]}`;
  }

  _escapeHtml(value) {
    return String(value ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }
}

customElements.define("bakalari-panel", BakalariPanel);
