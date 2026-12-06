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



def bt_dang5_p3_b2_c1_ds7(self):
    # Dạng 5: Tính tổng dãy phân số có quy luật 1/(n(n+k))
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        options = [
            (1, 1, 10),   # 1 - 1/10 = 0,9
            (1, 1, 20),   # 1 - 1/20 = 0,95
            (1, 1, 25),   # 1 - 1/25 = 0,96
            (1, 2, 10),   # 1/2 - 1/10 = 0,4
            (1, 2, 20),   # 1/2 - 1/20 = 0,45
            (1, 4, 20),   # 1/4 - 1/20 = 0,2
            (1, 5, 20),   # 1/5 - 1/20 = 0,15
            (2, 1, 25),   # 1 - 1/25 = 0,96 (tử 2)
            (2, 1, 50),   # 1 - 1/50 = 0,98 (tử 2)
            (3, 1, 25),   # 1 - 1/25 = 0,96 (tử 3)
            (3, 2, 20)    # 1/2 - 1/20 = 0,45 (tử 3)
        ]
        k, a, b = random.choice(options)
        kq_frac = Fraction(1, a) - Fraction(1, b)
        kq_dec = Decimal(kq_frac.numerator) / Decimal(kq_frac.denominator)
        kq_str = str(kq_dec.normalize()).replace('.', ',')
        
        t1 = "\\dfrac{%s}{%s \\cdot %s}" % (k, a, a + k)
        t2 = "\\dfrac{%s}{%s \\cdot %s}" % (k, a + k, a + 2 * k)
        t3 = "\\dfrac{%s}{%s \\cdot %s}" % (k, a + 2 * k, a + 3 * k)
        tn = "\\dfrac{%s}{%s \\cdot %s}" % (k, b - k, b)
        
        f_a = "1" if a == 1 else "\\dfrac{1}{%s}" % a
        f_ak = "\\dfrac{1}{%s}" % (a + k)
        f_a2k = "\\dfrac{1}{%s}" % (a + 2 * k)
        f_bk = "\\dfrac{1}{%s}" % (b - k)
        f_b = "\\dfrac{1}{%s}" % b
        
        noidungcauhoi = (
            '''Tính giá trị của biểu thức $E = %s + %s + %s + \\dots + %s$ (viết kết quả dưới dạng số thập phân).'''
            % (t1, t2, t3, tn)
        )
        
        loigiai = (
            '''Nhận xét: Với mọi số tự nhiên $n \\ge 1$, ta có $\\dfrac{%s}{n(n+%s)} = \\dfrac{1}{n} - \\dfrac{1}{n+%s}$.\\\\
            Áp dụng công thức trên, ta được:\\\\
            $E = %s - %s + %s - %s + %s - %s + \\dots + %s - %s$\\\\
            $E = %s - %s = %s$.'''
            % (k, k, k, f_a, f_ak, f_ak, f_a2k, f_a2k, "\\dfrac{1}{%s}" % (a + 3 * k), f_bk, f_b, f_a, f_b, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
