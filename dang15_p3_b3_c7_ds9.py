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


def bt_dang15_p3_b3_c7_ds9(self):
    def fmt_vn(val):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        configs = [
            (20, 45, [100, 120, 140, 160, 180, 200]),
            (20, 36, [125, 150, 200, 250]),
            (16, 36, [125, 150, 175, 200, 250]),
            (24, 54, [150, 200, 250]),
            (30, 54, [100, 150, 200, 250]),
            (16, 48, [125, 150, 175, 200, 250]),
            (20, 48, [125, 150, 175, 200, 250]),
            (24, 45, [100, 200, 300]),
            (12, 45, [100, 200, 300]),
            (20, 42, [100, 150, 200, 250]),
            (20, 54, [100, 150, 200, 250]),
            (30, 36, [100, 150, 200, 250]),
            (32, 36, [125, 150, 175, 200, 250]),
        ]
        f1, f2, n_pool = random.choice(configs)
        n = random.choice(n_pool)
        m1 = (n * f1) // 100
        m2 = (n * f2) // 100
        m3 = n - m1 - m2
        y1 = Fraction(f1, 2)
        y2 = Fraction(f2, 3)
        ratio = y2 / y1
        y1_dec = Decimal(y1.numerator) / Decimal(y1.denominator)
        y2_dec = Decimal(y2.numerator) / Decimal(y2.denominator)
        ratio_dec = Decimal(ratio.numerator) / Decimal(ratio.denominator)
        kq_str = fmt_vn(ratio_dec)

        noidungcauhoi = ('''Bảng thống kê tuổi nghề (đơn vị: năm) của $%s$ kỹ sư tại một tập đoàn công nghệ gồm các nhóm: $[0; 2)$ có $%s$ người; $[2; 5)$ có $%s$ người; $[5; 10)$ có $%s$ người. Trên biểu đồ tần số tương đối dạng cột (với chiều cao mỗi cột tính bằng $y_i = \\dfrac{f_i}{l_i}$, trong đó $f_i$ tính theo $\\%%$, $l_i$ là độ dài nhóm), chiều cao cột của nhóm $[2; 5)$ gấp bao nhiêu lần chiều cao cột của nhóm $[0; 2)$?'''
                         % (n, m1, m2, m3))

        loigiai = ('''Nhóm $[0; 2)$ có $f_1 = \\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$ và độ dài $l_1 = 2 - 0 = 2$ nên $y_1 = \\dfrac{%s}{2} = %s$.\\\\
Nhóm $[2; 5)$ có $f_2 = \\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$ và độ dài $l_2 = 5 - 2 = 3$ nên $y_2 = \\dfrac{%s}{3} = %s$.\\\\
Vậy chiều cao cột của nhóm $[2; 5)$ gấp $\\dfrac{%s}{%s} = %s$ lần chiều cao cột của nhóm $[0; 2)$.'''
                   % (m1, n, f1, f1, fmt_vn(y1_dec), m2, n, f2, f2, fmt_vn(y2_dec), fmt_vn(y2_dec), fmt_vn(y1_dec), kq_str))

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
