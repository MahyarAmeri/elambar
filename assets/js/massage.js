$(document).ready(function () {
    function scrollDown() {
    $('#messages_container').animate({scrollTop:$('#messages_container').prop('scrollHeight')}, 1000);
}
    scrollDown()

})
// function scrollDown() {
//   $('#messages_container').animate({scrollTop:$('#messages_container').prop('scrollHeight')}, 1000);
// }