# -*- coding: utf-8 -*-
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

# Dạng 6: Khảo sát sự thay đổi thể tích hình chóp tứ giác đều khi thay đổi kích thước
def bt_dang6_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        k_a = random.choice([2, 3, 4])
        k_h = random.choice([2, 3, 5])
        while k_a**2 == k_h:
            k_h = random.choice([2, 3, 5])
        a = random.choice([6, 9, 12])
        h = k_h * random.choice([2, 3, 4])
        
        ti_so = Rational(k_a**2, k_h)
        str_ti_so = str(ti_so) if ti_so.q == 1 else '\\dfrac{%s}{%s}' % (ti_so.p, ti_so.q)
        V_dau = (a**2 * h) // 3
        V_moi = int(V_dau * ti_so)
        
        noidungcauhoi = ('''Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy bằng $a$ và chiều cao bằng $h$. Nếu tăng độ dài cạnh đáy lên $%s$ lần và giảm chiều cao đi $%s$ lần thì thể tích của hình chóp mới bằng bao nhiêu phần thể tích của hình chóp ban đầu? Hãy tính thể tích hình chóp mới khi $a = %s\\text{ cm}$ và $h = %s\\text{ cm}$.'''
                         % (k_a, k_h, a, h))
        
        loigiai = ('''- Thể tích của hình chóp tứ giác đều ban đầu có cạnh đáy $a$ và chiều cao $h$ là:\\
$V_1 = \\dfrac{1}{3} S_1 \\cdot h = \\dfrac{1}{3} a^2 h$.\\
- Khi tăng độ dài cạnh đáy lên $%s$ lần thì cạnh đáy mới là $a_2 = %s a$, nên diện tích đáy mới là:\\
$S_2 = (%s a)^2 = %s a^2$.\\
- Khi giảm chiều cao đi $%s$ lần thì chiều cao mới là $h_2 = \\dfrac{h}{%s}$.\\
- Thể tích của hình chóp tứ giác đều mới là:\\
$V_2 = \\dfrac{1}{3} S_2 \\cdot h_2 = \\dfrac{1}{3} \\cdot %s a^2 \\cdot \\dfrac{h}{%s} = %s \\cdot \\left(\\dfrac{1}{3} a^2 h\\right) = %s V_1$.\\
Vậy thể tích của hình chóp mới bằng $%s$ thể tích của hình chóp ban đầu.\\
- Thay $a = %s\\text{ cm}$ và $h = %s\\text{ cm}$, ta tính được:\\
$V_1 = \\dfrac{1}{3} \\cdot %s^2 \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
Thể tích của hình chóp mới là:\\
$V_2 = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.'''
                   % (k_a, k_a, k_a, k_a**2, k_h, k_h, k_a**2, k_h, str_ti_so, str_ti_so, str_ti_so, a, h, a, h, V_dau, str_ti_so, V_dau, V_moi))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
