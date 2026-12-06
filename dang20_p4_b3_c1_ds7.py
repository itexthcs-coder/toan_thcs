# -*- coding: utf-8 -*-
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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D


def bt_dang20_p4_b3_c1_ds7(self):
    # Dạng 20: Ứng dụng Kinh tế – Tài chính (Tính tiền lãi kép ngân hàng, làm tròn đến hàng nghìn)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc_trieu = random.choice([40, 50, 60, 80, 100])
        goc_dong = Decimal(goc_trieu) * Decimal('1000000')
        lai_phan_tram = random.choice([5, 6, 7, 8])
        r_dec = Decimal(lai_phan_tram) / Decimal('100')
        nam = random.choice([3, 4, 5])
        
        he_so_1r = Decimal('1') + r_dec
        tong_tien = goc_dong * (he_so_1r ** nam)
        tien_lai = tong_tien - goc_dong
        tien_lai_tron = tien_lai.quantize(Decimal('1E3'), rounding=ROUND_HALF_UP)
        tien_lai_int = int(tien_lai_tron)
        
        str_r = str(r_dec).replace('.', ',')
        str_1r = str(he_so_1r).replace('.', ',')
        str_tong_raw = f"{tong_tien:,.2f}".replace(',', ' ').replace('.', ',')
        str_lai_tron = f"{tien_lai_int:,}".replace(',', '\\,')
        
        noidungcauhoi = ("""Bác An gửi tiết kiệm số tiền ban đầu là $%s$ triệu đồng vào ngân hàng với lãi suất $%s\\%%/$năm theo hình thức lãi kép (tiền lãi sau mỗi năm được nhập vào vốn gốc để tính lãi cho năm tiếp theo). Biết công thức tính tổng số tiền cả gốc lẫn lãi sau $n$ năm là $T = A \\cdot (1 + r)^n$ (trong đó $A$ là tiền gốc, $r$ là lãi suất mỗi năm). Hãy viết biểu thức lũy thừa biểu thị số tiền bác An nhận được sau $%s$ năm và tính xem sau $%s$ năm bác An lãi được bao nhiêu tiền (làm tròn đến hàng nghìn đồng).""" % (
            goc_trieu, lai_phan_tram, nam, nam
        ))
        
        loigiai = ("""Ta có số tiền gốc ban đầu là $A = %s\\,000\\,000$ đồng và lãi suất mỗi năm là $r = %s\\%% = %s$.\\\\
Biểu thức lũy thừa biểu thị tổng số tiền cả gốc lẫn lãi bác An nhận được sau $%s$ năm là:\\\\
$T = %s\\,000\\,000 \\cdot (1 + %s)^{%s} = %s\\,000\\,000 \\cdot (%s)^{%s}$ (đồng).\\\\
Tính giá trị biểu thức trên, ta được tổng số tiền cả gốc lẫn lãi là:\\\\
$T \\approx %s$ (đồng).\\\\
Số tiền lãi bác An nhận được sau $%s$ năm là:\\\\
$T - A \\approx %s - %s\\,000\\,000 \\approx %s$ (đồng).\\\\
Vậy sau $%s$ năm bác An lãi được khoảng $%s$ đồng.""" % (
            goc_trieu, lai_phan_tram, str_r,
            nam, goc_trieu, str_r, nam, goc_trieu, str_1r, nam,
            str_tong_raw,
            nam, str_tong_raw, goc_trieu, str_lai_tron,
            nam, str_lai_tron
        ))
        
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
