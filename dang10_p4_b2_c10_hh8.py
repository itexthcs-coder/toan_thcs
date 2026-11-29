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

# Dạng 10: Tìm chiều cao hình chóp tam giác đều có cùng thể tích với hình chóp tứ giác đều
def bt_dang10_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a1 = random.choice([6, 8, 10, 12])
        h1 = random.choice([9, 12, 15])
        a2 = random.choice([6, 8, 10, 12])
        
        S1 = a1 * a1
        V = (S1 * h1) // 3
        # S2 = a2^2 * sqrt(3) / 4
        # V = 1/3 * S2 * h2 => h2 = 3*V / S2 = 4*a1^2*h1 / (a2^2 * sqrt(3))
        h2_val = Decimal(str(4 * (a1**2) * h1 / ((a2**2) * math.sqrt(3)))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        str_h2 = str(h2_val).replace('.', ',')
        
        S2_tu = a2**2
        S2_rutgon = Rational(S2_tu, 4)
        str_S2 = ('%s\\sqrt{3}' % S2_rutgon.p) if S2_rutgon.q == 1 else ('\\dfrac{%s\\sqrt{3}}{%s}' % (S2_rutgon.p, S2_rutgon.q))
        
        noidungcauhoi = ('''Một hình chóp tứ giác đều có cạnh đáy bằng $%s\\text{ cm}$ và một hình chóp tam giác đều có cạnh đáy bằng $%s\\text{ cm}$. Biết hai hình chóp này có thể tích bằng nhau và chiều cao của hình chóp tứ giác đều là $%s\\text{ cm}$. Tính chiều cao của hình chóp tam giác đều (làm tròn kết quả đến chữ số thập phân thứ hai).'''
                         % (a1, a2, h1))
        
        loigiai = ('''- Diện tích đáy của hình chóp tứ giác đều là: $S_1 = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
- Thể tích của hình chóp tứ giác đều là:\\
$V = \\dfrac{1}{3} S_1 \\cdot h_1 = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
- Đáy của hình chóp tam giác đều là tam giác đều cạnh $a_2 = %s\\text{ cm}$. Chiều cao của tam giác đều đáy này là:\\
$h_{\\text{đáy}} = \\sqrt{%s^2 - \\left(\\dfrac{%s}{2}\\right)^2} = \\sqrt{%s - %s} = \\sqrt{%s} = %s\\sqrt{3}\\text{ (cm)}$.\\
- Diện tích mặt đáy của hình chóp tam giác đều là:\\
$S_2 = \\dfrac{1}{2} \\cdot %s \\cdot %s\\sqrt{3} = %s\\text{ (cm}^2\\text{)}$.\\
- Vì hình chóp tam giác đều có cùng thể tích $V = %s\\text{ cm}^3$ nên từ công thức $V = \\dfrac{1}{3} S_2 \\cdot h_2$, ta có chiều cao $h_2$ của hình chóp tam giác đều là:\\
$h_2 = \\dfrac{3V}{S_2} = \\dfrac{3 \\cdot %s}{%s} \\approx %s\\text{ (cm)}$.\\
Vậy chiều cao của hình chóp tam giác đều khoảng $%s\\text{ cm}$.'''
                   % (a1, S1, S1, h1, V, a2, a2, a2, a2**2, (a2//2)**2, 3*(a2//2)**2, a2//2, a2, a2//2, str_S2, V, V, str_S2, str_h2, str_h2))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
