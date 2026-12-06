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



def bt_dang12_p3_b2_c1_ds7(self):
    # Dạng 12: Tìm số hữu tỉ c biết trung bình cộng của a, b, c bằng m
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            a_val = Decimal(random.choice(['-4.2', '-3.8', '-2.6', '-1.4', '1.8', '2.4', '3.6']))
            mau_b = random.choice([2, 4, 5])
            tu_b = random.choice([i for i in range(1, mau_b) if math.gcd(i, mau_b) == 1])
            nguyen_b = random.choice([1, 2, 3])
            b_val = Decimal(nguyen_b) + Decimal(tu_b) / Decimal(mau_b)
            
            tbc_val = Decimal(random.choice(['-2.5', '-1.5', '-1.2', '-0.5', '0.5', '1.2', '1.5']))
            tong_val = tbc_val * Decimal(3)
            c_val = tong_val - (a_val + b_val)
            
            kq_str = str(int(c_val)) if c_val == int(c_val) else str(c_val.normalize()).replace('.', ',')
            if len(kq_str) <= 4 and -999 < float(c_val) < 9999:
                break
        
        str_a = str(a_val).replace('.', ',')
        str_b_hon = "%s\\dfrac{%s}{%s}" % (nguyen_b, tu_b, mau_b)
        str_b_dec = str(b_val.normalize()).replace('.', ',')
        str_tbc = str(tbc_val).replace('.', ',')
        str_tong = str(int(tong_val)) if tong_val == int(tong_val) else str(tong_val.normalize()).replace('.', ',')
        ab_sum = a_val + b_val
        str_ab = str(int(ab_sum)) if ab_sum == int(ab_sum) else str(ab_sum.normalize()).replace('.', ',')
        
        noidungcauhoi = (
            '''Cho ba số hữu tỉ $a = %s$; $b = %s$ và $c$. Biết trung bình cộng của ba số này bằng $%s$. Tìm giá trị của $c$.'''
            % (str_a, str_b_hon, str_tbc)
        )
        
        loigiai = (
            '''Tổng của ba số hữu tỉ $a, b, c$ là:\\\\
            $a + b + c = 3 \\cdot \\left(%s\\right) = %s$.\\\\
            Đổi hỗn số $b = %s = %s$.\\\\
            Tổng của hai số $a$ và $b$ là: $a + b = %s + %s = %s$.\\\\
            Vậy giá trị của $c$ là: $c = %s - \\left(%s\\right) = %s$.'''
            % (str_tbc, str_tong, str_b_hon, str_b_dec, str_a, str_b_dec, str_ab, str_tong, str_ab, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
