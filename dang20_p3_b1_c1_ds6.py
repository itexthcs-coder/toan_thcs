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

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang20_p3_b1_c1_ds6(self):
    # Tính tỉ số (hoặc tổng ngày) để đáp án cực gọn <= 4 ký tự:
    # Ví dụ: A là tập các tháng có 31 ngày trong năm dương lịch (7 tháng), B là tập các tháng có 30 ngày (4 tháng) -> tổng số ngày hoặc tỉ số = 7/4 = 1,75 (4 ký tự!)
    # Hoặc xét trong 1 quý / 6 tháng đầu năm / 6 tháng cuối năm:
    # Cho 2 chế độ:
    # Mode 1: A là các tháng 31 ngày trong năm (7 phần tử), B là các tháng 30 ngày (4 phần tử). Tỉ số phần tử của A và B = 1,75
    # Mode 2: A là các tháng 31 ngày thuộc nửa cuối năm {7, 8, 10, 12} (4 tháng), tính tổng số ngày hoặc tỉ số với nửa đầu năm {1, 3, 5} (3 tháng): 4/3 không gọn.
    # Tốt hơn: random các kịch bản tỉ số hoặc tổng ngày/tháng gọn <= 4 ký tự!
    # Kịch bản A: Tháng 31 ngày (7 tháng) vs 30 ngày (4 tháng) -> tỉ số = 1,75
    # Kịch bản B: Nửa đầu năm (Tháng 1..6) có tập các tháng 30 ngày (Tháng 4, 6 -> 2 tháng), nửa cuối năm có (Tháng 9, 11 -> 2 tháng) -> tổng 60 ngày hoặc 120 ngày
    # Kịch bản C: Tổng số ngày của các tháng thuộc giao giữa tập tháng có 31 ngày và tập các tháng của Quý (ví dụ Quý III: 7, 8, 9 -> giao là 7, 8 -> 62 ngày; Quý IV: 10, 11, 12 -> giao là 10, 12 -> 62 ngày; Quý I (năm không nhuận): 1, 2, 3 -> giao 1, 3 -> 62 ngày; Quý II: 4, 5, 6 -> giao 5 -> 31 ngày)
    # Kịch bản D: Tổng số ngày của các tháng thuộc tập A (30 ngày: 4, 6, 9, 11) trong 1 năm -> 120 ngày!
    configs = [
        ('Quý I (gồm Tháng 1, Tháng 2, Tháng 3)', '\\text{Tháng } 1; \\text{Tháng } 3', 62),
        ('Quý II (gồm Tháng 4, Tháng 5, Tháng 6)', '\\text{Tháng } 5', 31),
        ('Quý III (gồm Tháng 7, Tháng 8, Tháng 9)', '\\text{Tháng } 7; \\text{Tháng } 8', 62),
        ('Quý IV (gồm Tháng 10, Tháng 11, Tháng 12)', '\\text{Tháng } 10; \\text{Tháng } 12', 62),
        ('6 tháng đầu năm (từ Tháng 1 đến Tháng 6)', '\\text{Tháng } 1; \\text{Tháng } 3; \\text{Tháng } 5', 93),
        ('6 tháng cuối năm (từ Tháng 7 đến Tháng 12)', '\\text{Tháng } 7; \\text{Tháng } 8; \\text{Tháng } 10; \\text{Tháng } 12', 124),
    ]
    ten_khoang, s_giao, tong_ngay = random.choice(configs)

    noidungcauhoi = ('Trong năm dương lịch, gọi $A$ là tập hợp các tháng có $31$ ngày và $B$ là tập hợp các tháng thuộc %s. Tổng số ngày của tất cả các tháng thuộc tập hợp $A \\cap B$ bằng bao nhiêu ngày?' % ten_khoang)
    dapan = '\\shortans[0]{$%s$}\n' % str(tong_ngay)
    cnt = tong_ngay // 31
    loigiai = ('Trong một năm dương lịch, các tháng có $31$ ngày gồm Tháng $1, 3, 5, 7, 8, 10, 12$.\\\\Giao của $A$ và $B$ là tập hợp $A \\cap B = \\{%s\\}$, gồm $%s$ tháng đều có $31$ ngày.\\\\Tổng số ngày cần tìm là: $%s \\cdot 31 = %s$ (ngày).' % (s_giao, cnt, cnt, tong_ngay))

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
