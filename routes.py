from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/clients/')
async def get_clients(db: Session = Depends(get_db)):
    try:
        return await service.get_clients(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/clients/client_id/')
async def get_clients_client_id(client_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_clients_client_id(db, client_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/clients/')
async def post_clients(raw_data: schemas.PostClients, db: Session = Depends(get_db)):
    try:
        return await service.post_clients(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/clients/client_id/')
async def put_clients_client_id(raw_data: schemas.PutClientsClientId, db: Session = Depends(get_db)):
    try:
        return await service.put_clients_client_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/services/')
async def get_services(db: Session = Depends(get_db)):
    try:
        return await service.get_services(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/clients/client_id/')
async def delete_clients_client_id(client_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_clients_client_id(db, client_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/staff_resources/resource_id/')
async def get_staff_resources_resource_id(resource_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_staff_resources_resource_id(db, resource_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/staff_resources/')
async def post_staff_resources(raw_data: schemas.PostStaffResources, db: Session = Depends(get_db)):
    try:
        return await service.post_staff_resources(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/staff_resources/resource_id/')
async def put_staff_resources_resource_id(raw_data: schemas.PutStaffResourcesResourceId, db: Session = Depends(get_db)):
    try:
        return await service.put_staff_resources_resource_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/staff_resources/resource_id/')
async def delete_staff_resources_resource_id(resource_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_staff_resources_resource_id(db, resource_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/staff_resources/')
async def get_staff_resources(db: Session = Depends(get_db)):
    try:
        return await service.get_staff_resources(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/services/service_id/')
async def get_services_service_id(service_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_services_service_id(db, service_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/services/service_id/')
async def put_services_service_id(raw_data: schemas.PutServicesServiceId, db: Session = Depends(get_db)):
    try:
        return await service.put_services_service_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/services/')
async def post_services(raw_data: schemas.PostServices, db: Session = Depends(get_db)):
    try:
        return await service.post_services(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/services/service_id/')
async def delete_services_service_id(service_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_services_service_id(db, service_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/appointments/')
async def get_appointments(db: Session = Depends(get_db)):
    try:
        return await service.get_appointments(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/appointments/')
async def post_appointments(raw_data: schemas.PostAppointments, db: Session = Depends(get_db)):
    try:
        return await service.post_appointments(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/appointments/appointment_id/')
async def put_appointments_appointment_id(raw_data: schemas.PutAppointmentsAppointmentId, db: Session = Depends(get_db)):
    try:
        return await service.put_appointments_appointment_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/appointments/appointment_id/')
async def get_appointments_appointment_id(appointment_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_appointments_appointment_id(db, appointment_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/appointments/appointment_id/')
async def delete_appointments_appointment_id(appointment_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_appointments_appointment_id(db, appointment_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

