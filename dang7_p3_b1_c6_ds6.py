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

def bt_dang7_p3_b1_c6_ds6(self):
    # Dạng 7: Rút gọn phân số có tử số và mẫu số chứa tích và hiệu/tổng rồi tính tổng tử + mẫu tối giản
    a = random.choice([5, 7, 11, 13])
    b = random.choice([12, 14, 15, 16])
    c = random.choice([3, 4, 5, 6])
    d = random.choice([2, 3, 4, 5])
    while b - c <= 1:
        c = 3
    m = b - c
    # Mau so: d * x1 + d * x2 sao cho x1 + x2 chia het cho m hoac bang m*k
    k_mul = random.choice([2, 3, 4])
    x1 = random.choice([3, 4, 5])
    x2 = m - x1
    while x2 <= 0:
        x1 = 2
        x2 = m - 2
    # Tu = a * m, Mau = d * k_mul * (x1 + x2) hoac Mau = d * (x1 + x2)
    tu_val = a * m
    mau_val = d * m
    fr = Fraction(tu_val, mau_val)
    ans = fr.numerator + fr.denominator
    kq_str = str(ans)

    noidungcauhoi = ('Rút gọn biểu thức $A = \\dfrac{%s \\cdot %s - %s \\cdot %s}{%s \\cdot %s + %s \\cdot %s}$ về phân số tối giản $\\dfrac{p}{q}$ với $q > 0$. Giá trị của $p + q$ bằng bao nhiêu?' % (a, b, a, c, d, x1, d, x2))
    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    gcd_ad = math.gcd(a, d)
    loigiai = ('Áp dụng tính chất phân phối của phép nhân đối với phép cộng và phép trừ:\\\\Tử số: $%s \\cdot %s - %s \\cdot %s = %s \\cdot (%s - %s) = %s \\cdot %s$.\\\\Mẫu số: $%s \\cdot %s + %s \\cdot %s = %s \\cdot (%s + %s) = %s \\cdot %s$.\\\\Suy ra $A = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$.\\\\Rút gọn đến phân số tối giản (chia cho $%s$) ta được $A = \\dfrac{%s}{%s}$.\\\\Vậy $p + q = %s + %s = %s$.' % (a, b, a, c, a, b, c, a, m, d, x1, d, x2, d, x1, x2, d, m, a, m, d, m, a, d, gcd_ad, fr.numerator, fr.denominator, fr.numerator, fr.denominator, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
