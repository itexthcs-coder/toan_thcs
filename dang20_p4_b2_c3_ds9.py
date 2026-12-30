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


def bt_dang20_p4_b2_c3_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        bo_so = [
            (Rational(2, 1), Rational(2, 3)),
            (Rational(3, 2), Rational(1, 2)),
            (Rational(4, 3), Rational(1, 1)),
            (Rational(3, 1), Rational(1, 2)),
            (Rational(2, 1), Rational(1, 2))
        ]
        p, q = random.choice(bo_so)
        S1 = random.choice([200, 320, 450, 500, 720])
        
        sum_sq = p**2 + q**2
        ratio_d = sqrt(sum_sq / 2)

        # Nội dung câu hỏi
        noidungcauhoi = ('''Một khu đất quy hoạch ban đầu có dạng hình vuông với diện tích là $S_1 = %s\\text{ m}^2$. Do mở rộng dự án, người ta điều chỉnh khu đất thành một hình chữ nhật có chiều dài bằng $%s$ lần cạnh hình vuông ban đầu và chiều rộng bằng $%s$ cạnh hình vuông ban đầu. Tính tỉ số giữa đường chéo của khu đất hình chữ nhật mới và đường chéo của khu đất hình vuông ban đầu.'''
                         % (S1, latex(p), latex(q)))

        # Nội dung lời giải
        loigiai = ('''Gọi $a$ ($\\text{m}$) là độ dài cạnh của khu đất hình vuông ban đầu ($a = \\sqrt{%s} > 0$).\\\\
        Áp dụng định lí Pythagore, độ dài đường chéo của khu đất hình vuông ban đầu là:
        $$d_1 = \\sqrt{a^2 + a^2} = \\sqrt{2a^2} = a\\sqrt{2}\\text{ (m)}.$$
        Khu đất hình chữ nhật mới có chiều dài là $%sa$ ($\\text{m}$) và chiều rộng là $%sa$ ($\\text{m}$). Độ dài đường chéo của khu đất hình chữ nhật mới là:
        $$d_2 = \\sqrt{\\left(%sa\\right)^2 + \\left(%sa\\right)^2} = \\sqrt{\\left(%s + %s\\right)a^2} = \\sqrt{%sa^2} = a\\sqrt{%s}\\text{ (m)}.$$
        Áp dụng quy tắc chia các căn bậc hai, tỉ số giữa đường chéo khu đất mới và khu đất ban đầu là:
        $$\\dfrac{d_2}{d_1} = \\dfrac{a\\sqrt{%s}}{a\\sqrt{2}} = \\sqrt{\\dfrac{%s}{2}} = %s.$$'''
                   % (S1,
                      latex(p), latex(q),
                      latex(p), latex(q), latex(p**2), latex(q**2), latex(sum_sq), latex(sum_sq),
                      latex(sum_sq), latex(sum_sq), latex(ratio_d)))

    # Xuất câu hỏi tự luận
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
