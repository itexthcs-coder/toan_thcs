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



def bt_dang7_p3_b2_c1_ds7(self):
    # Dạng 7: Tìm x dạng (a/b)x + c = d
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            mau_a = random.choice([2, 4, 5])
            tu_a = random.choice([i for i in range(1, 10) if math.gcd(i, mau_a) == 1])
            
            # Chọn nghiệm x đẹp
            x_val = Decimal(random.choice(['-4.5', '-3.5', '-3', '-2.5', '-2', '-1.5', '1.5', '2', '2.5', '3', '3.5', '4.5']))
            c_val = Decimal(random.choice(['-2.5', '-1.75', '-1.5', '-1.25', '1.25', '1.5', '1.75', '2.5']))
            
            ax_frac = Fraction(tu_a, mau_a) * Fraction(str(x_val))
            d_frac = ax_frac + Fraction(str(c_val))
            
            if d_frac.denominator in [2, 4, 5] and d_frac.numerator != 0:
                if x_val == int(x_val):
                    kq_str = str(int(x_val))
                else:
                    kq_str = str(x_val.normalize()).replace('.', ',')
                if len(kq_str) <= 4:
                    break
        
        str_a = "\\dfrac{%s}{%s}" % (tu_a, mau_a)
        dau_c = "+" if c_val > 0 else "-"
        str_abs_c = str(abs(c_val)).replace('.', ',')
        str_d = "\\dfrac{%s}{%s}" % (d_frac.numerator, d_frac.denominator)
        
        dec_a = Decimal(tu_a) / Decimal(mau_a)
        str_dec_a = str(dec_a.normalize()).replace('.', ',')
        dec_d = Decimal(d_frac.numerator) / Decimal(d_frac.denominator)
        str_dec_d = str(dec_d.normalize()).replace('.', ',')
        
        ax_dec = Decimal(ax_frac.numerator) / Decimal(ax_frac.denominator)
        str_ax_dec = str(ax_dec.normalize()).replace('.', ',')
        
        noidungcauhoi = (
            '''Tìm số hữu tỉ $x$ thỏa mãn $%sx %s %s = %s$.'''
            % (str_a, dau_c, str_abs_c, str_d)
        )
        
        dau_chuyen = "-" if c_val > 0 else "+"
        loigiai = (
            '''Đổi các phân số sang số thập phân: $%s = %s$ và $%s = %s$.\\\\
            Ta có:\\\\
            $%sx %s %s = %s$\\\\
            $%sx = %s %s %s$\\\\
            $%sx = %s$\\\\
            $x = %s : %s = %s$.'''
            % (str_a, str_dec_a, str_d, str_dec_d,
               str_dec_a, dau_c, str_abs_c, str_dec_d,
               str_dec_a, str_dec_d, dau_chuyen, str_abs_c,
               str_dec_a, str_ax_dec,
               str_ax_dec, str_dec_a, kq_str)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % kq_str

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
