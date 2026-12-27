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

def bt_dang9_p3_b1_c6_ds6(self):
    # Dạng 9: Chuyển đổi số đo thời gian hoặc khối lượng về phân số tối giản rồi viết dạng thập phân (<= 4 ký tự)
    mode = random.choice(['time_dec', 'sum_ab'])
    if mode == 'time_dec':
        # So phut chia 60 cho so thap phan <= 9,99 (4 ky tu, v.d. 0,25; 0,75; 1,25; 1,75; 2,25; 2,75; 3,25; 3,75; 1,5; 2,5; 0,4; 0,8; 1,2; 1,6)
        mins = random.choice([15, 24, 36, 45, 48, 75, 90, 105, 135, 150, 165, 195])
        fr = Fraction(mins, 60)
        dec = Decimal(mins) / Decimal(60)
        s = format(dec.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        kq_str = s.replace('.', ',')
        noidungcauhoi = ('Viết số đo thời gian $%s$ phút dưới dạng phân số tối giản theo đơn vị giờ, rồi đổi phân số đó ra số thập phân (dùng dấu phẩy). Kết quả bằng bao nhiêu giờ?' % (mins))
        loigiai = ('Đổi $%s$ phút $= \\dfrac{%s}{60}$ giờ $= \\dfrac{%s}{%s}$ giờ (tối giản).\\\\Thực hiện phép chia $%s : %s = %s$ giờ.\\\\Vậy đáp án là $%s$.' % (mins, mins, fr.numerator, fr.denominator, fr.numerator, fr.denominator, kq_str, kq_str))
    else:
        mins = random.choice([12, 18, 24, 25, 35, 42, 48, 50, 54, 70, 72, 84, 96, 108])
        fr = Fraction(mins, 60)
        ans = fr.numerator + fr.denominator
        kq_str = str(ans)
        noidungcauhoi = ('Khi viết số đo thời gian $%s$ phút theo đơn vị giờ dưới dạng phân số tối giản $\\dfrac{a}{b}$ ($b > 0$), giá trị của tổng $a + b$ bằng bao nhiêu?' % (mins))
        loigiai = ('Ta có $%s$ phút $= \\dfrac{%s}{60}$ giờ. Chia cả tử số và mẫu số cho ước chung lớn nhất là $%s$, được phân số tối giản $\\dfrac{%s}{%s}$ giờ.\\\\Vậy $a + b = %s + %s = %s$.' % (mins, mins, math.gcd(mins, 60), fr.numerator, fr.denominator, fr.numerator, fr.denominator, kq_str))

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
