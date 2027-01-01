import { prisma } from "@repo/db";
import { AuthModel } from "./models";
import { tryParse } from "elysia/type-system/utils";


export abstract class AuthService {
    static async emailSignup(body: AuthModel.EmailSchemaSignup) : Promise<AuthModel.EmailSignupSuccess | AuthModel.EmailSignupFailed>{
        try {
            const { email, password, name } = body

            const hashedPassword  = await Bun.password.hash(password,{algorithm : "argon2id", timeCost : 7} )
            
            const user = await prisma.orm.public.User.create({
                email: email,
                passwordHash: hashedPassword,
                name: name,
                updateAt: new Date()
            })

            return {
                id : user.id,
                msg : "User successfully logged in"
            }
        } catch (e:any) {
            if (e?.code === "P2002") {
                return { msg: "Email already in use" }
            }
            return { msg: "Something went wrong" }
        }
    }

    static async emailSignin(body : AuthModel.EmailSigninSchema){
        try{
            const { email, password } = body

            const user = await prisma.orm.public.User.where({
                email : email
            }).first()

            if(!user || !user.passwordHash){
                return {
                    msg : "incorrect email or password"
                }
            }
            const veriyPassword = await Bun.password.verify(password, user.passwordHash)
            if(!veriyPassword){
                return {
                    msg : "incorrect password"
                }
            }
            return {
                id : user.id,
                msg : "welcome back"
            }
        }catch(e){
            console.error(e) // don't swallow silently
            return { msg: "Something went wrong" }
        }
    }
    
}