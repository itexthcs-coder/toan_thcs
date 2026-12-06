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



def bt_dang2_p3_b2_c1_ds7(self):
    # Dạng 2: Quy đổi giữa phân số và số thập phân để đặt thừa số chung
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        pairs_c = [
            (Decimal('1.2'), 6, 5), (Decimal('1.4'), 7, 5), (Decimal('1.6'), 8, 5),
            (Decimal('1.8'), 9, 5), (Decimal('2.4'), 12, 5), (Decimal('2.5'), 5, 2),
            (Decimal('3.5'), 7, 2), (Decimal('1.25'), 5, 4), (Decimal('1.75'), 7, 4),
            (Decimal('2.25'), 9, 4), (Decimal('0.75'), 3, 4), (Decimal('0.8'), 4, 5)
        ]
        while True:
            dec_c, tu_c, mau_c = random.choice(pairs_c)
            # Tạo 2 số sao cho tổng của chúng là số nguyên hoặc số thập phân đẹp
            dec_b = Decimal(random.choice(['-3.25', '-2.75', '-1.25', '1.25', '2.75', '3.25', '-4.5', '4.5']))
            target_sum = Decimal(random.choice([-10, -8, -6, -5, -4, 4, 5, 6, 8, 10]))
            dec_a = target_sum - dec_b
            
            # Biểu diễn dec_a dưới dạng phân số
            frac_a = Fraction(str(dec_a))
            if frac_a.denominator in [2, 4, 5] and frac_a.numerator != 0:
                kq_dec = dec_c * target_sum
                if kq_dec == int(kq_dec):
                    kq_str = str(int(kq_dec))
                else:
                    kq_str = str(kq_dec.normalize()).replace('.', ',')
                if len(kq_str) <= 4 and -999 < float(kq_dec) < 9999:
                    break
        
        str_dec_c = str(dec_c).replace('.', ',')
        str_frac_c = "\\dfrac{%s}{%s}" % (tu_c, mau_c)
        str_frac_a = "\\dfrac{%s}{%s}" % (frac_a.numerator, frac_a.denominator)
        if frac_a < 0:
            str_frac_a_ngoac = "\\left(%s\\right)" % str_frac_a
        else:
            str_frac_a_ngoac = str_frac_a
            
        str_dec_a = str(dec_a).replace('.', ',')
        str_dec_b = str(dec_b).replace('.', ',')
        str_dec_b_ngoac = "\\left(%s\\right)" % str_dec_b if dec_b < 0 else str_dec_b
        str_sum = str(int(target_sum))
        
        noidungcauhoi = (
            '''Tính giá trị của biểu thức $B = %s \\cdot %s + %s \\cdot %s$.'''
            % (str_dec_c, str_frac_a_ngoac, str_frac_c, str_dec_b_ngoac)
        )
        
        loigiai = (
            '''Đổi các số hữu tỉ về dạng số thập phân: $%s = %s$ và $%s = %s$.\\\\
            Khi đó, ta có:\\\\
            $B = %s \\cdot %s + %s \\cdot %s$\\\\
            $B = %s \\cdot \\left(%s + %s\\right)$\\\\
            $B = %s \\cdot %s = %s$.'''
            % (str_frac_c, str_dec_c, str_frac_a, str_dec_a,
               str_dec_c, str_dec_a if dec_a > 0 else "\\left(%s\\right)" % str_dec_a, str_dec_c, str_dec_b_ngoac,
               str_dec_c, str_dec_a, str_dec_b_ngoac,
               str_dec_c, str_sum, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
