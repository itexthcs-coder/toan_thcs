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

def bt_dang20_p3_b1_c4_hh6(self):
    # Tong quang duong S = 6*a + 4*b (chia het cho v hoac ra thap phan dep <= 4 ky tu)
    configs = [
        (4, 3, 12, 3),    # (24+12)/12 = 3 -> 3 phut; k=1
        (5, 3, 15, 2),    # (30+12)/15 = 2,8
        (6, 3, 20, 2),    # (36+12)/20 = 2,4
        (5, 6, 15, 3),    # (30+24)/15 = 3,6
        (7, 3, 12, 4),    # (42+12)/12 = 4,5
        (4, 6, 16, 3),    # (24+24)/16 = 3 -> neu 2 vong?
        (5, 4, 20, 2),    # (30+16)/20 = 2,3
        (7, 6, 20, 1),    # (42+24)/20 = 3,3
        (8, 6, 16, 1),    # (48+24)/16 = 4,5
        (6, 9, 24, 1),    # (36+36)/24 = 3
        (5, 9, 20, 1),    # (30+36)/20 = 3,3
        (9, 3, 24, 1),    # (54+12)/24 = 2,75
    ]
    a, b, v, _ = random.choice(configs)
    cv_lg = 6 * a
    cv_hv = 4 * b
    tong_s = cv_lg + cv_hv
    t_frac = Fraction(tong_s, v)
    t_dec = (Decimal(t_frac.numerator) / Decimal(t_frac.denominator)).normalize()
    if t_dec == t_dec.to_integral_value():
        kq_str = str(int(t_dec))
    else:
        kq_str = str(t_dec).replace('.', ',')

    noidungcauhoi = ('Trong công viên có một bồn hoa hình lục giác đều cạnh $%s\\text{ m}$ và một bồn hoa hình vuông cạnh $%s\\text{ m}$. Một rô-bốt tưới cây di chuyển với vận tốc $%s\\text{ m/phút}$ đi hết đúng $1$ vòng xung quanh bồn hoa lục giác đều rồi đi tiếp đúng $1$ vòng xung quanh bồn hoa hình vuông (không kể thời gian chuyển giữa hai bồn). Tổng thời gian rô-bốt di chuyển hết bao nhiêu phút? (Nếu là số thập phân thì dùng dấu phẩy).' % (a, b, v))
    loigiai = (
        'Chu vi bồn hoa hình lục giác đều là: $6 \\cdot %s = %s\\text{ (m)}$.\\\\'
        'Chu vi bồn hoa hình vuông là: $4 \\cdot %s = %s\\text{ (m)}$.\\\\'
        'Tổng quãng đường rô-bốt di chuyển là: $%s + %s = %s\\text{ (m)}$.\\\\'
        'Thời gian rô-bốt di chuyển là: $%s : %s = %s\\text{ (phút)}$.\\\\'
        'Vậy đáp án là $%s$.' % (a, cv_lg, b, cv_hv, cv_lg, cv_hv, tong_s, tong_s, v, kq_str, kq_str)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
