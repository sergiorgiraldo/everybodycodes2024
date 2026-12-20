// Get the current file name
function getCurrentFileName() {
	const currentUrl = window.location.href;
	const fileName = currentUrl.substring(currentUrl.lastIndexOf("/") + 1);
	return fileName.replace(".html", "");
}

// Navigate to the previous or next day
function navigateTo(direction) {
	const currentQuest = parseInt(getCurrentFileName().replace("quest", ""));
	let newQuest;

	if (direction === "prev") {
		newQuest = currentQuest - 1;
	} 
	else {
		newQuest = currentQuest + 1;
	}

	if (newQuest < 10) {
		newQuest = "0" + newQuest;
	}

	if (newQuest >= 1 && newQuest <= 20) {
		window.location.href = `quest${newQuest}.html`;
	} 
	else {
		alert(
			`You are already at the ${
				direction === "prev" ? "first" : "last"
			} day.`
		);
	}
}
