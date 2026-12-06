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


def bt_dang18_p4_b3_c1_ds7(self):
    # Dạng 18: Ứng dụng Vật lý – Tính độ dài năm ánh sáng viết dưới dạng chuẩn khoa học a.10^n
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        so_nam = random.choice([1, 2, 3, 4])
        val_raw = Decimal('9.4608') * Decimal(so_nam)
        if val_raw >= Decimal('10'):
            a_dec = (val_raw / Decimal('10')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            exp_10 = 13
        else:
            a_dec = val_raw.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            exp_10 = 12
        str_a = str(a_dec).replace('.', ',')
        str_raw = str(val_raw).replace('.', ',')
        
        noidungcauhoi = ("""Ánh sáng truyền đi trong chân không với vận tốc xấp xỉ $3 \\cdot 10^5\\text{ km/s}$. Biết một năm ánh sáng là quãng đường ánh sáng đi được trong $1$ năm (tính tròn là $365$ ngày). Hãy viết biểu thức tính quãng đường ánh sáng đi được trong $%s$ năm theo đơn vị kilômét, sau đó tính giá trị gần đúng dưới dạng $a \\cdot 10^n$ (với $1 \\le a < 10$, làm tròn $a$ đến chữ số thập phân thứ hai).""" % (
            so_nam
        ))
        
        loigiai = ("""Đổi $1$ năm $= 365$ ngày $= 365 \\cdot 24$ giờ $= 365 \\cdot 24 \\cdot 3\\,600$ giây $= 31\\,536\\,000\\text{ giây} = 3,1536 \\cdot 10^7\\text{ giây}$.\\\\
Thời gian ánh sáng truyền đi trong $%s$ năm là: $%s \\cdot 3,1536 \\cdot 10^7$ (giây).\\\\
Biểu thức tính quãng đường ánh sáng đi được trong $%s$ năm là:\\\\
$S = (3 \\cdot 10^5) \\cdot (%s \\cdot 3,1536 \\cdot 10^7) = (3 \\cdot %s \\cdot 3,1536) \\cdot (10^5 \\cdot 10^7) = %s \\cdot 10^{12}\\text{ (km)}$.\\\\
Viết dưới dạng chuẩn $a \\cdot 10^n$ ($1 \\le a < 10$) và làm tròn $a$ đến chữ số thập phân thứ hai, ta được:\\\\
$S \\approx %s \\cdot 10^{%s}\\text{ (km)}$.""" % (
            so_nam, so_nam, so_nam,
            so_nam, so_nam, str_raw,
            str_a, exp_10
        ))
        
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
