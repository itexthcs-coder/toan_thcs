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

def bt_dang1_p3_b3_c1_ds7(self):
    # Dạng 1: Tính giá trị biểu thức lũy thừa phân thức bằng cách đưa về cùng cơ số nguyên tố
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a = random.choice([2, 3, 4, 5])
        b = random.choice([2, 3, 4, 5])
        c = random.choice([2, 3, 5])
        # A = (4^a * 9^b + 6^(2b) * 2^(2a - 2b) * c) / (8^(a - 1) * 3^(2b + 1) - 6^(2b))
        # Chọn tham số để số mũ đẹp và kết quả hữu tỉ đẹp
        m = random.randint(4, 6)
        n = random.randint(4, 5)
        k = random.choice([2, 3, 5])
        # Tử: 4^m * 9^n + 6^(2n) * 2^(2m - 2n) * k = 2^(2m) * 3^(2n) * (1 + k)
        # Mẫu: 2^(2m) * 3^(2n + 1) - 2^(2m - 1) * 3^(2n) = 2^(2m - 1) * 3^(2n) * (2 * 3 - 1) = 5 * 2^(2m - 1) * 3^(2n)
        # Khi đó A = 2 * (1 + k) / 5
        p1 = 2 * m - 2 * n
        p2 = 2 * m - 1
        p3 = 2 * n + 1
        val = Decimal(2 * (1 + k)) / Decimal(5)
        kq = val.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')
        if kq_str.endswith(',0'):
            kq_str = kq_str[:-2]
            
        noidungcauhoi = ('''Tính giá trị của biểu thức $A = \\dfrac{4^{%s} \\cdot 9^{%s} + 6^{%s} \\cdot 2^{%s} \\cdot %s}{2^{%s} \\cdot 3^{%s} - 2^{%s} \\cdot 3^{%s}}$.'''
                         % (m, n, 2*n, p1, k, 2*m, p3, p2, 2*n))
        
        dapan = '\n\\shortans[0]{$%s$}\n' % (str(kq_str))
        
        loigiai = ('''Ta phân tích các cơ số ra thừa số nguyên tố và đặt nhân tử chung ở tử và mẫu:\\\\
$A = \\dfrac{(2^2)^{%s} \\cdot (3^2)^{%s} + (2 \\cdot 3)^{%s} \\cdot 2^{%s} \\cdot %s}{2^{%s} \\cdot 3^{%s} - 2^{%s} \\cdot 3^{%s}}$\\\\
$A = \\dfrac{2^{%s} \\cdot 3^{%s} + 2^{%s} \\cdot 3^{%s} \\cdot 2^{%s} \\cdot %s}{2^{%s} \\cdot 3^{%s} \\cdot (2 \\cdot 3 - 1)}$\\\\
$A = \\dfrac{2^{%s} \\cdot 3^{%s} + 2^{%s} \\cdot 3^{%s} \\cdot %s}{2^{%s} \\cdot 3^{%s} \\cdot 5}$\\\\
$A = \\dfrac{2^{%s} \\cdot 3^{%s} \\cdot (1 + %s)}{2^{%s} \\cdot 3^{%s} \\cdot 5} = \\dfrac{2 \\cdot %s}{5} = %s$.'''
                   % (m, n, 2*n, p1, k, 2*m, p3, p2, 2*n,
                      2*m, 2*n, 2*n, 2*n, p1, k, p2, 2*n,
                      2*m, 2*n, 2*m, 2*n, k, p2, 2*n,
                      2*m, 2*n, k, p2, 2*n, 1 + k, kq_str))
                   
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
