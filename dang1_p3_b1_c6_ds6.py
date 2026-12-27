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

def bt_dang1_p3_b1_c6_ds6(self):
    # Dạng 1: Rút gọn phân số về phân số tối giản mẫu dương a/b rồi tính tổng a + b hoặc b - a
    pairs = [(-7, 12), (-5, 12), (-4, 9), (-3, 11), (5, 12), (7, 15), (-8, 15), (9, 16), (-11, 18)]
    p, q = random.choice(pairs)
    k = random.choice([-12, -9, -8, -7, -6, 6, 7, 8, 9, 12])
    tu, mau = p * k, q * k

    ask_sum = random.choice([True, False])
    ans = (p + q) if ask_sum else (q - p)
    kq_str = str(ans)

    if ask_sum:
        noidungcauhoi = ('Rút gọn phân số $\\dfrac{%s}{%s}$ về dạng phân số tối giản $\\dfrac{a}{b}$ với mẫu số $b > 0$. Giá trị của tổng $a + b$ bằng bao nhiêu?' % (tu, mau))
        loigiai = ('Chia cả tử số và mẫu số của phân số $\\dfrac{%s}{%s}$ cho $%s$ (có giá trị tuyệt đối là ước chung lớn nhất của $|%s|$ và $|%s|$), ta được phân số tối giản có mẫu dương là:\\\\$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\Do đó $a = %s$ và $b = %s$, suy ra $a + b = (%s) + %s = %s$.\\\\Vậy đáp án là $%s$.' % (tu, mau, k, tu, mau, tu, mau, p, q, p, q, p, q, kq_str, kq_str))
    else:
        noidungcauhoi = ('Rút gọn phân số $\\dfrac{%s}{%s}$ về dạng phân số tối giản $\\dfrac{a}{b}$ với mẫu số $b > 0$. Giá trị của hiệu $b - a$ bằng bao nhiêu?' % (tu, mau))
        loigiai = ('Chia cả tử số và mẫu số của phân số $\\dfrac{%s}{%s}$ cho $%s$, ta được phân số tối giản có mẫu dương là:\\\\$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\Do đó $a = %s$ và $b = %s$, suy ra $b - a = %s - (%s) = %s$.\\\\Vậy đáp án là $%s$.' % (tu, mau, k, tu, mau, p, q, p, q, q, p, kq_str, kq_str))

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
