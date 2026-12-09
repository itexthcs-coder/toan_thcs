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

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f') if '.' in format(val, 'f') else format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)

def bt_dang3_p4_b3_c6_ds7(self):
    # Dạng 3: Chia một số thành ba phần tỉ lệ thuận với các số thập phân và phân số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_du_lieu = [
            ('0,5', '\\\\dfrac{2}{3}', '1,25', 6, 8, 15, 12),
            ('0,4', '\\\\dfrac{3}{5}', '1,2', 2, 3, 6, 5),
            ('0,75', '\\\\dfrac{1}{2}', '1,25', 3, 2, 5, 4),
            ('0,6', '\\\\dfrac{4}{5}', '1,4', 3, 4, 7, 5),
            ('0,25', '\\\\dfrac{3}{4}', '1,5', 1, 3, 6, 4)
        ]
        s1_str, s2_str, s3_str, m1, m2, m3, mau_chung = random.choice(bo_du_lieu)
        k = random.randint(3, 10)
        tong = k * (m1 + m2 + m3)
        a_val, b_val, c_val = k * m1, k * m2, k * m3

        noidungcauhoi = ('''Chia số $%s$ thành ba phần $a, b, c$ sao cho $a, b, c$ lần lượt tỉ lệ thuận với $%s$; $%s$ và $%s$.''' % (tong, s1_str, s2_str, s3_str))

        loigiai = ('''Đổi và quy đồng mẫu số các tỉ số đã cho về cùng mẫu số là $%s$:\\\\
$%s = \\dfrac{%s}{%s}$; $\\quad %s = \\dfrac{%s}{%s}$; $\\quad %s = \\dfrac{%s}{%s}$.\\\\
Vì $a, b, c$ lần lượt tỉ lệ thuận với $%s$; $%s$ và $%s$ nên ta có:\\\\
$$\\dfrac{a}{\\dfrac{%s}{%s}} = \\dfrac{b}{\\dfrac{%s}{%s}} = \\dfrac{c}{\\dfrac{%s}{%s}} \\Rightarrow \\dfrac{a}{%s} = \\dfrac{b}{%s} = \\dfrac{c}{%s}$$
Áp dụng tính chất của dãy tỉ số bằng nhau với $a + b + c = %s$, ta được:\\\\
$$\\dfrac{a}{%s} = \\dfrac{b}{%s} = \\dfrac{c}{%s} = \\dfrac{a + b + c}{%s + %s + %s} = \\dfrac{%s}{%s} = %s$$
Suy ra:\\\\
$a = %s \\cdot %s = %s$;\\\\
$b = %s \\cdot %s = %s$;\\\\
$c = %s \\cdot %s = %s$.\\\\
Vậy ba phần cần tìm lần lượt là $%s$; $%s$ và $%s$.''' % (
            mau_chung,
            s1_str, m1, mau_chung, s2_str, m2, mau_chung, s3_str, m3, mau_chung,
            s1_str, s2_str, s3_str,
            m1, mau_chung, m2, mau_chung, m3, mau_chung, m1, m2, m3,
            tong,
            m1, m2, m3, m1, m2, m3, tong, m1 + m2 + m3, k,
            k, m1, a_val,
            k, m2, b_val,
            k, m3, c_val,
            a_val, b_val, c_val
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
