function higherorderfunction(fn){
    fn()

}
function f1()
{
    console.log("inside function f1")
}
function f2()
{
    console.log("inside the function f2")
}

higherorderfunction(f1)
higherorderfunction(f2)
