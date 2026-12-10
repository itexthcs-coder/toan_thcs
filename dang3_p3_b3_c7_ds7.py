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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang3_p3_b3_c7_ds7(self):
    # Dạng 3: Tìm hệ số tự do của đa thức H(x) trong đẳng thức cộng đa thức với số thập phân
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a4 = random.randint(2, 8)
        b3 = random.randint(2, 8)
        c2 = random.randint(2, 8)
        d1 = random.randint(2, 8)
        
        # Chọn số thập phân 1 chữ số sau dấu phẩy sao cho tổng <= 9.9 (tối đa 3-4 ký tự)
        e_int = random.randint(12, 48) # tương ứng -1,2 đến -4,8
        f_int = random.randint(11, 49) # tương ứng +1,1 đến +4,9
        
        dec_e = Decimal(e_int) / Decimal(10)
        dec_f = Decimal(f_int) / Decimal(10)
        kq_dec = dec_f + dec_e # vì H(x) + (... - dec_e) = (... + dec_f) => hệ số tự do = dec_f - (-dec_e)
        
        str_e = str(dec_e).replace('.', ',')
        str_f = str(dec_f).replace('.', ',')
        str_kq = str(kq_dec).replace('.', ',')
        
        noidungcauhoi = ('''Tìm hệ số tự do của đa thức $H(x)$ biết:\\\\
$H(x) + (%sx^4 - %sx^2 + %sx - %s) = %sx^4 + %sx^3 - %sx^2 + %sx + %s$.'''
                         % (a4, c2, d1, str_e, a4, b3, c2, d1, str_f))
        
        loigiai = ('''Từ đẳng thức đã cho, áp dụng quy tắc chuyển vế đối với đa thức ta có:\\\\
$H(x) = (%sx^4 + %sx^3 - %sx^2 + %sx + %s) - (%sx^4 - %sx^2 + %sx - %s)$.\\\\
Bỏ dấu ngoặc và nhóm các hạng tử cùng bậc:\\\\
$H(x) = %sx^4 + %sx^3 - %sx^2 + %sx + %s - %sx^4 + %sx^2 - %sx + %s$\\\\
$= (%sx^4 - %sx^4) + %sx^3 + (-%sx^2 + %sx^2) + (%sx - %sx) + (%s + %s)$\\\\
$= %sx^3 + %s$.\\\\
Vậy hệ số tự do của đa thức $H(x)$ là $%s$.'''
                   % (a4, b3, c2, d1, str_f, a4, c2, d1, str_e,
                      a4, b3, c2, d1, str_f, a4, c2, d1, str_e,
                      a4, a4, b3, c2, c2, d1, d1, str_f, str_e,
                      b3, str_kq, str_kq))
        
        dapan = '\\shortans[0]{$%s$}\n' % str_kq

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
