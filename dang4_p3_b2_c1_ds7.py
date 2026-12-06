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



def bt_dang4_p3_b2_c1_ds7(self):
    # Dạng 4: Áp dụng tính chất (a + b) : c + (d - b) : c = (a + d) : c
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            mau_c = random.choice([6, 8, 10, 12, 15])
            tu_c = random.choice([i for i in range(3, 12) if math.gcd(i, mau_c) == 1])
            
            mau_b = random.choice([3, 5, 6, 7])
            tu_b = random.choice([i for i in range(1, 10) if math.gcd(i, mau_b) == 1])
            
            dec_a = Decimal(random.choice(['-1.25', '-1.75', '-2.25', '-2.75', '-3.25', '-1.5', '-2.5']))
            sum_ad = Decimal(random.choice(['2.5', '3.5', '4.5', '5.5', '6.5', '3', '4', '5', '6']))
            dec_d = sum_ad - dec_a
            
            frac_d = Fraction(str(dec_d))
            if frac_d.denominator not in [2, 4]:
                continue
                
            kq_frac = Fraction(str(sum_ad)) * Fraction(mau_c, tu_c)
            kq_dec = Decimal(kq_frac.numerator) / Decimal(kq_frac.denominator)
            if kq_dec == int(kq_dec):
                kq_str = str(int(kq_dec))
            else:
                kq_str = str(kq_dec.normalize()).replace('.', ',')
            if len(kq_str) <= 4 and -999 < float(kq_dec) < 9999:
                break
        
        str_dec_a = str(dec_a).replace('.', ',')
        str_frac_b = "\\dfrac{%s}{%s}" % (tu_b, mau_b)
        str_frac_c = "\\dfrac{%s}{%s}" % (tu_c, mau_c)
        str_frac_c_inv = "\\dfrac{%s}{%s}" % (mau_c, tu_c)
        str_frac_d = "\\dfrac{%s}{%s}" % (frac_d.numerator, frac_d.denominator)
        str_sum_ad = str(sum_ad).replace('.', ',')
        
        noidungcauhoi = (
            '''Tính giá trị của biểu thức $D = \\left(%s + %s\\right) : %s + \\left(%s - %s\\right) : %s$.'''
            % (str_dec_a, str_frac_b, str_frac_c, str_frac_d, str_frac_b, str_frac_c)
        )
        
        loigiai = (
            '''Áp dụng tính chất phân phối của phép chia đối với phép cộng, ta có:\\\\
            $D = \\left(%s + %s + %s - %s\\right) : %s$\\\\
            $D = \\left(%s + %s\\right) \\cdot %s$\\\\
            $D = %s \\cdot %s = %s$.'''
            % (str_dec_a, str_frac_b, str_frac_d, str_frac_b, str_frac_c,
               str_dec_a, str_frac_d, str_frac_c_inv,
               str_sum_ad, str_frac_c_inv, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
