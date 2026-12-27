import ViewProducts from "./ViewProducts";

/*
import LiveText from './LiveText.jsx';
import ToDoList from './ToDoList';
import Image from './Image';
import '../css/Mainpage.css';
import {useState} from 'react';
function Mainpage(){
    let [show,setShow]=useState(true);
    let changeshow=()=>{
        setShow(!show);
        console.log(show);
    }
    return(
        <main className='mainpage'>
            {show? <Image/>:" "}
        
            <button onClick={changeshow}> hide/show</button>
        
        </main>
    );
}
export default Mainpage;
*/
function Mainpage(){
    return(
        <main>
            <ViewProducts/>
        </main>
    );
}
export default Mainpage;