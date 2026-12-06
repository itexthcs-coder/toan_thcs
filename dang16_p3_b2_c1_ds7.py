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



def bt_dang16_p3_b2_c1_ds7(self):
    # Dạng 16: Bài toán thực tế - Biến động số dư tài khoản ngân hàng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            dau_tuan = Decimal(random.choice(['10.5', '12.5', '15.2', '18.4', '20.5', '25.6']))
            tien_dien = Decimal(random.choice(['1.15', '1.35', '1.45', '1.65', '1.85']))
            tien_thuong = Decimal(random.choice(['3.5', '4.2', '4.8', '5.4', '6.5']))
            
            mau_sach = random.choice([4, 5])
            tu_sach = random.choice([i for i in range(1, mau_sach) if math.gcd(i, mau_sach) == 1])
            tien_sach_dec = Decimal(tu_sach) / Decimal(mau_sach)
            
            cuoi_tuan = dau_tuan - tien_dien + tien_thuong - tien_sach_dec
            kq_str = str(int(cuoi_tuan)) if cuoi_tuan == int(cuoi_tuan) else str(cuoi_tuan.normalize()).replace('.', ',')
            if len(kq_str) <= 4 and cuoi_tuan > 0:
                break
        
        s_dau = str(dau_tuan).replace('.', ',')
        s_dien = str(tien_dien).replace('.', ',')
        s_thuong = str(tien_thuong).replace('.', ',')
        s_sach_frac = "\\dfrac{%s}{%s}" % (tu_sach, mau_sach)
        s_sach_dec = str(tien_sach_dec.normalize()).replace('.', ',')
        
        noidungcauhoi = (
            '''Đầu tuần, tài khoản ngân hàng của anh Minh có số dư là $%s$ triệu đồng. Trong tuần, anh thực hiện các giao dịch được thống kê trong bảng sau:\\\\
            \\begin{center}
            \\begin{tabular}{|l|c|c|c|}
            \\hline
            Giao dịch & Thanh toán tiền điện & Nhận tiền thưởng & Chuyển khoản mua sách \\\\
            \\hline
            Số tiền (triệu đồng) & $-%s$ & $+%s$ & $-%s$ \\\\
            \\hline
            \\end{tabular}
            \\end{center}
            Hỏi cuối tuần, số dư trong tài khoản của anh Minh là bao nhiêu triệu đồng?'''
            % (s_dau, s_dien, s_thuong, s_sach_frac)
        )
        
        loigiai = (
            '''Đổi phân số $\\dfrac{%s}{%s} = %s$.\\\\
            Số dư cuối tuần trong tài khoản của anh Minh là:\\\\
            $%s - %s + %s - %s = %s$ (triệu đồng).'''
            % (tu_sach, mau_sach, s_sach_dec,
               s_dau, s_dien, s_thuong, s_sach_dec, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
