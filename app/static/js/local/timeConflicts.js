$(document).ready(function () {
    // Keep the server's order (grouped by time slot); search box comes with DataTables
    $('#timeConflictsTable').DataTable({
        paging: false,
        order: []
    });

    // Results of the "Check for schedule conflicts" form, earliest overlap first
    $('#proposedConflictsTable').DataTable({
        paging: false,
        order: []
    });
});
