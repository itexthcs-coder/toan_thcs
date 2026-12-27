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


def bt_dang2_p3_b2_c6_ds6(self):
    # Dạng 2: Quy đồng mẫu ba phân số có mẫu dạng lũy thừa nguyên tố và tính tổng các thừa số phụ
    cfgs = [
        ((2, 1, 0), (1, 2, 0), (1, 1, 1), (2, 2, 1), 180),
        ((3, 1, 0), (2, 2, 0), (1, 1, 1), (3, 2, 1), 360),
        ((2, 2, 0), (1, 1, 1), (0, 2, 1), (2, 2, 1), 180),
        ((3, 1, 0), (1, 2, 0), (2, 0, 1), (3, 2, 1), 360),
        ((2, 1, 1), (1, 2, 0), (3, 1, 0), (3, 2, 1), 360),
        ((1, 2, 0), (2, 1, 0), (0, 1, 1), (2, 2, 1), 180)
    ]
    e1, e2, e3, em, mc = random.choice(cfgs)

    def fmt_pow(e):
        parts = []
        bases = [2, 3, 5]
        for b, exp in zip(bases, e):
            if exp == 1:
                parts.append(str(b))
            elif exp > 1:
                parts.append('%s^{%s}' % (b, exp))
        return ' \\cdot '.join(parts)

    def val(e):
        return (2 ** e[0]) * (3 ** e[1]) * (5 ** e[2])

    m1, m2, m3 = val(e1), val(e2), val(e3)
    ts1, ts2, ts3 = mc // m1, mc // m2, mc // m3
    S = ts1 + ts2 + ts3

    primes_ok = [7, 11, 13, 17, 19, -7, -11, -13]
    a1, a2, a3 = random.sample(primes_ok, 3)

    s1, s2, s3 = fmt_pow(e1), fmt_pow(e2), fmt_pow(e3)
    sm = fmt_pow(em)
    kq_str = str(S)

    noidungcauhoi = ('''Khi quy đồng mẫu ba phân số $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ về cùng mẫu số chung nhỏ nhất (dương), tổng của ba thừa số phụ tương ứng bằng bao nhiêu?'''
                     % (a1, s1, a2, s2, a3, s3))

    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    loigiai = ('''Các phân số đều đã tối giản vì các tử số không chia hết cho $2$, $3$ và $5$.\\\\
Mẫu số chung nhỏ nhất là tích các thừa số nguyên tố chung và riêng với số mũ lớn nhất:\\\\
$M = %s = %s$.\\\\
Các mẫu riêng lần lượt bằng $%s = %s$; $%s = %s$ và $%s = %s$.\\\\
Thừa số phụ tương ứng của ba phân số lần lượt là: $%s : %s = %s$; $%s : %s = %s$; $%s : %s = %s$.\\\\
Tổng các thừa số phụ bằng: $%s + %s + %s = %s$.\\\\
Vậy đáp án là $%s$.'''
               % (sm, mc,
                  s1, m1, s2, m2, s3, m3,
                  mc, m1, ts1, mc, m2, ts2, mc, m3, ts3,
                  ts1, ts2, ts3, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
