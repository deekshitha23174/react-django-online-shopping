import iddcard from '../assets/idcard.jpg'
import '../css/image.css';
import {useEffect} from 'react';
import { useState } from 'react';
function Image(){
    let [data,setData]=useState('');
    useEffect(()=>{
        console.log('compound mounteed');
        return ()=>{
            console.log('component unmounted');
        }
    },[]);
    
    return(
        <div className='image'>
            <img src={iddcard} alt="" />
            <input type="text" onChange={(event)=>setData(event.target.value)}/>
            <p>{data}</p>
        </div>
    );
}
export default Image;