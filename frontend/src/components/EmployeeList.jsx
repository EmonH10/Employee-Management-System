import React from 'react'
import API from '../services/employeeService'

const EmployeeList = () => {

    function getData() {

        API.get('employee/')
            .then((response) => {
                console.log(response.data);
            })
            .catch((error) => {
                console.log(error);
            });

    }
    return (
        <div>
            <h1>Employee Management</h1>
            <button onClick={getData}>Get Employees</button>
        </div>
    )
}

export default EmployeeList
