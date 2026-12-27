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

def bt_dang3_p1_b1_c6_ds6(self):
    # Dạng 3: Nhận biết cách viết cho ta một phân số trong các cách viết đã cho
    mode = random.choice(['tim_phanso', 'tim_khong_phanso'])
    tu_ok = random.choice([-9, -7, -5, -3, 0, 3, 5, 7, 9])
    mau_ok = random.choice([-8, -5, -4, 4, 7, 9])
    ps_ok = '$\\dfrac{%s}{%s}$' % (tu_ok, mau_ok)

    dec_num = random.choice(['1,5', '2,5', '-3,2', '0,4', '-1,8'])
    den_dec = random.choice([-4, 5, 7, -9])
    ps_dec = '$\\dfrac{%s}{%s}$' % (dec_num, den_dec)

    num_z = random.choice([-6, -3, 2, 4, 8])
    ps_zero = '$\\dfrac{%s}{0}$' % (num_z)

    dec_den = random.choice(['2,4', '-0,5', '1,25', '-3,5'])
    num_d2 = random.choice([3, -5, 7])
    ps_den_dec = '$\\dfrac{%s}{%s}$' % (num_d2, dec_den)

    tu_ok2 = random.choice([-11, -4, 5, 7])
    mau_ok2 = random.choice([-9, 6, 13])
    ps_ok2 = '$\\dfrac{%s}{%s}$' % (tu_ok2, mau_ok2)

    tu_ok3 = random.choice([0, -2, 8])
    mau_ok3 = random.choice([5, -7])
    ps_ok3 = '$\\dfrac{%s}{%s}$' % (tu_ok3, mau_ok3)

    if mode == 'tim_phanso':
        noidungcauhoi = ('Cách viết nào sau đây cho ta một phân số?')
        list_1 = ['\\True ' + ps_ok, ps_dec, ps_zero, ps_den_dec]
        random.shuffle(list_1)
        loigiai = ('Cách viết %s là một phân số vì tử số $%s \\in \\mathbb{Z}$ và mẫu số $%s \\in \\mathbb{Z}, %s \\neq 0$.\\\\Các cách viết còn lại không phải phân số vì có chứa số thập phân ($%s$ hoặc $%s$) hoặc có mẫu số bằng $0$ (%s).' % (ps_ok, tu_ok, mau_ok, mau_ok, dec_num, dec_den, ps_zero))
    else:
        bad_pick = random.choice([
            (ps_dec, 'vì tử số $%s$ không phải số nguyên' % dec_num),
            (ps_zero, 'vì mẫu số bằng $0$ (vi phạm điều kiện mẫu khác $0$)'),
            (ps_den_dec, 'vì mẫu số $%s$ không phải số nguyên' % dec_den)
        ])
        noidungcauhoi = ('Cách viết nào sau đây \\textbf{không} phải là phân số?')
        list_1 = ['\\True ' + bad_pick[0], ps_ok, ps_ok2, ps_ok3]
        random.shuffle(list_1)
        loigiai = ('Cách viết %s không phải là phân số %s.\\\\Các cách viết còn lại đều có tử số và mẫu số là các số nguyên với mẫu số khác $0$ nên đều là phân số.' % (bad_pick[0], bad_pick[1]))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[0]) + '}\n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
