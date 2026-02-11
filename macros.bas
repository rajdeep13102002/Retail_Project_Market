
' Module: AutoRefreshPivot
Sub RefreshPivotAndSendEmail()
    ' Refresh all pivot tables in the workbook
    Dim pt As PivotTable
    Dim ws As Worksheet
    For Each ws In ThisWorkbook.Worksheets
        For Each pt In ws.PivotTables
            pt.RefreshTable
        Next pt
    Next ws
    ' Example of sending a notification email (requires Outlook)
    Dim OutApp As Object
    Dim OutMail As Object
    Set OutApp = CreateObject("Outlook.Application")
    Set OutMail = OutApp.CreateItem(0)
    With OutMail
        .To = "manager@example.com"
        .Subject = "Weekly Sales Pivot Report"
        .Body = "The pivot tables have been refreshed. Please check the updated Sales Report workbook."
        .Send
    End With
    Set OutMail = Nothing
    Set OutApp = Nothing
End Sub
