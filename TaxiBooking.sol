// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract TaxiBooking {

    address public passenger;
    address public driver;
    uint256 public fare;

    enum BookingStatus {
        Available,
        Booked,
        Completed,
        Confirmed
    }

    BookingStatus public status = BookingStatus.Available;

    function bookTaxi(address _driver) public payable {
    require(status == BookingStatus.Available, "Taxi already booked");
    require(_driver != address(0), "Invalid driver");
    require(_driver != msg.sender, "Passenger cannot be the driver");
    require(msg.value > 0, "Payment required"); 
    

passenger = msg.sender;
driver = _driver;
fare = msg.value;
status = BookingStatus.Booked;
}


function completeJourney() public {
    require(
        status == BookingStatus.Booked,
        "Journey is not booked"
    );

    require(msg.sender == driver, "Only the driver can complete the journey");

status = BookingStatus.Completed;
}
function confirmArrival() public {
    require(status == BookingStatus.Completed, "Journey is not completed");
    require(msg.sender == passenger, "Only the passenger can confirm arrival");

    status = BookingStatus.Confirmed;

    (bool success, ) = payable(driver).call{value: fare}("");
    require(success, "Payment failed");
}
}