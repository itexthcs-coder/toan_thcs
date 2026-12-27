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


def bt_dang1_p3_b2_c6_ds6(self):
    # Dạng 1: Rút gọn rồi quy đồng ba phân số (có mẫu âm) về mẫu chung nhỏ nhất dương, tính tổng các tử số mới
    while True:
        b1, b2, b3 = random.sample([2, 3, 4, 5, 6, 8, 9, 10, 12], 3)
        mc = math.lcm(b1, b2, b3)
        if not (12 <= mc <= 60):
            continue
        k1 = random.randint(2, 5)
        k2 = random.randint(2, 5)
        k3 = random.randint(2, 5)
        found = False
        for _ in range(50):
            a1 = random.choice([x for x in range(-7, 8) if x != 0 and math.gcd(abs(x), b1) == 1])
            a2 = random.choice([x for x in range(-7, 8) if x != 0 and math.gcd(abs(x), b2) == 1])
            a3 = random.choice([x for x in range(-7, 8) if x != 0 and math.gcd(abs(x), b3) == 1])
            n1 = a1 * (mc // b1)
            n2 = (-a2) * (mc // b2)
            n3 = a3 * (mc // b3)
            S = n1 + n2 + n3
            if -99 <= S <= 99:
                found = True
                break
        if found:
            break

    t1, m1 = a1 * k1, b1 * k1
    t2, m2 = a2 * k2, -b2 * k2
    t3, m3 = a3 * k3, b3 * k3
    kq_str = str(S)

    noidungcauhoi = ('''Cho ba phân số $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$. Sau khi rút gọn về phân số tối giản có mẫu dương rồi quy đồng cả ba phân số về cùng mẫu số chung nhỏ nhất (dương), tổng của ba tử số mới bằng bao nhiêu?''' % (t1, m1, t2, m2, t3, m3))

    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    loigiai = ('''Rút gọn các phân số về phân số tối giản có mẫu dương:\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Mẫu số chung nhỏ nhất là $\\text{BCNN}(%s, %s, %s) = %s$.\\\\
Quy đồng mẫu chung $%s$ ta được các phân số mới lần lượt là: $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$.\\\\
Tổng của ba tử số mới là: $(%s) + (%s) + (%s) = %s$.\\\\
Vậy đáp án là $%s$.'''
               % (t1, m1, a1, b1,
                  t2, m2, -a2, b2,
                  t3, m3, a3, b3,
                  b1, b2, b3, mc,
                  mc,
                  n1, mc, n2, mc, n3, mc,
                  n1, n2, n3, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
