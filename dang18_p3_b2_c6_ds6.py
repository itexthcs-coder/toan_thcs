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


def bt_dang18_p3_b2_c6_ds6(self):
    # Dạng 18: Chia đều N lít mật ong (hoặc kg gạo) vào k phần -> hỗn số dương -> số thập phân
    while True:
        k = random.choice([4, 5, 8, 10])
        if k == 8:
            r = random.choice([2, 4, 6])
        else:
            r = random.choice([i for i in range(1, k)])
        q = random.randint(2, 8)
        N = q * k + r
        fr = Fraction(N, k)
        dec_val = Decimal(fr.numerator) / Decimal(fr.denominator)
        s = format(dec_val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        kq_str = s.replace('.', ',')
        if len(kq_str) <= 4:
            break

    fr_part = Fraction(r, k)
    item, unit, cont = random.choice([
        ('gạo', 'kg', 'túi'),
        ('mật ong', 'lít', 'can'),
        ('đậu xanh', 'kg', 'gói')
    ])

    noidungcauhoi = ('''Một cửa hàng chia đều $%s\\text{ %s}$ %s vào $%s$ %s giống hệt nhau. Biểu diễn lượng hàng trong mỗi %s dưới dạng hỗn số dương rồi đổi sang số thập phân (dùng dấu phẩy). Kết quả bằng bao nhiêu %s?''' % (N, unit, item, k, cont, cont, unit))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Lượng %s trong mỗi %s là: $%s : %s = \\dfrac{%s}{%s}\\text{ (%s)}$.\\\\
Chia $%s$ cho $%s$ được thương $%s$ và số dư $%s$, nên viết dưới dạng hỗn số dương là: $%s\\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}\\text{ (%s)}$.\\\\
Đổi sang số thập phân: $%s + \\dfrac{%s}{%s} = %s\\text{ (%s)}$.\\\\
Vậy đáp án là $%s$.'''
               % (item, cont, N, k, N, k, unit,
                  N, k, q, r,
                  q, r, k, q, fr_part.numerator, fr_part.denominator, unit,
                  q, fr_part.numerator, fr_part.denominator, kq_str, unit, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
