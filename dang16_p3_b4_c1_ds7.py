import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang16_p3_b4_c1_ds7(self):
    # Dạng 16: Bài toán thực tế quản lí tài chính cá nhân có bảng minh họa
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            dau_thang_dec = random.choice([125, 145, 155, 165, 185])
            luong_dec = random.choice([145, 155, 175, 185, 205])
            tong = Rational(dau_thang_dec + luong_dec, 10)
            if tong.q != 1 or int(tong) % 3 != 0:
                continue
            tien_nha = tong / 3
            sinh_hoat_dec = random.choice([35, 45, 55, 65])
            sinh_hoat = Rational(sinh_hoat_dec, 10)
            con_lai = tong - tien_nha - sinh_hoat
            dec_kq = Decimal(con_lai.p) / Decimal(con_lai.q)
            if len(str(dec_kq).replace('.', ',')) <= 4 and 0 < float(con_lai) < 9999:
                break
        
        dt_str = str(Decimal(dau_thang_dec)/Decimal(10)).replace('.', ',')
        luong_str = str(Decimal(luong_dec)/Decimal(10)).replace('.', ',')
        tong_str = str(int(tong))
        nha_str = str(int(tien_nha))
        sh_str = str(Decimal(sinh_hoat_dec)/Decimal(10)).replace('.', ',')
        kq_str = str(dec_kq).replace('.', ',')
        
        noidungcauhoi = ('''Đầu tháng, tài khoản ngân hàng của anh Minh có $%s$ triệu đồng. Bảng dưới đây thống kê các khoản thu và chi của anh Minh trong tháng:\\\\
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Nội dung giao dịch} & \\textbf{Số tiền (triệu đồng)} \\\\
\\hline
Nhận lương tháng & $+%s$ \\\\
\\hline
Trả tiền thuê nhà & $-\\frac{1}{3}$ tổng số tiền hiện có \\\\
\\hline
Chi tiêu sinh hoạt & $-%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Hỏi cuối tháng trong tài khoản của anh Minh còn lại bao nhiêu triệu đồng (kết quả viết dưới dạng số thập phân)?'''
                         % (dt_str, luong_str, sh_str))
        
        loigiai = ('''Tổng số tiền anh Minh có sau khi nhận lương là:\\\\
$%s + %s = %s$ (triệu đồng).\\\\
Số tiền trả thuê nhà là:\\\\
$\\frac{1}{3} \\cdot %s = %s$ (triệu đồng).\\\\
Số tiền còn lại trong tài khoản của anh Minh vào cuối tháng là:\\\\
$%s - %s - %s = %s$ (triệu đồng).'''
                   % (dt_str, luong_str, tong_str,
                      tong_str, nha_str,
                      tong_str, nha_str, sh_str, kq_str))
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
