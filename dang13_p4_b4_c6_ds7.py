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

def bt_dang13_p4_b4_c6_ds7(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        # Dạng 13: Tìm phân số bằng một phân số cho trước dựa vào tính chất tỉ lệ nghịch
        bo_ps = [(4, 7, 3, 2, 6, 9), (3, 5, 4, 3, 6, 8), (2, 5, 3, 2, 6, 5), (5, 8, 2, 1, 5, 8)]
        tu0, mau0, p, q, c_tu, c_mau = random.choice(bo_ps)
        # Đặt tử = tu0 * k, mẫu = mau0 * k.
        # Điều kiện: p*(tu0*k + c_tu) = q*(mau0*k - c_mau)
        # => (q*mau0 - p*tu0)*k = p*c_tu + q*c_mau
        mau_k = q * mau0 - p * tu0
        tu_k = p * c_tu + q * c_mau
        # Điều chỉnh k sao cho nguyên dương bằng cách nhân hệ số nếu cần
        scale = random.randint(1, 3)
        c_tu_s = c_tu * scale
        c_mau_s = c_mau * scale
        k = (tu_k * scale) // mau_k
        tu_moi = tu0 * k
        mau_moi = mau0 * k

        noidungcauhoi = ('''Tìm một phân số có giá trị bằng $\\dfrac{%s}{%s}$, biết rằng nếu cộng thêm $%s$ vào tử số và bớt đi $%s$ ở mẫu số thì tử số mới và mẫu số mới tỉ lệ nghịch với $%s$ và $%s$.''' % (
            tu0, mau0, c_tu_s, c_mau_s, p, q
        ))

        loigiai = ('''Gọi tử số và mẫu số của phân số cần tìm lần lượt là $a$ và $b$ ($b \\neq 0$).\\\\*
        Vì phân số có giá trị bằng $\\dfrac{%s}{%s}$ nên ta có $\\dfrac{a}{b} = \\dfrac{%s}{%s}$, suy ra $a = %sk$ và $b = %sk$ ($k \\neq 0$).\\\\*
        Khi cộng thêm $%s$ vào tử số và bớt đi $%s$ ở mẫu số, ta được tử số mới là $%sk + %s$ và mẫu số mới là $%sk - %s$.\\\\*
        Vì tử số mới và mẫu số mới tỉ lệ nghịch với $%s$ và $%s$ nên ta có:
        $$%s(%sk + %s) = %s(%sk - %s)$$
        $$%sk + %s = %sk - %s$$
        $$%sk - %sk = %s + %s$$
        $$%sk = %s \\Rightarrow k = %s.$$
        Suy ra $a = %s \\cdot %s = %s$ và $b = %s \\cdot %s = %s$.\\\\*
        Vậy phân số cần tìm là $\\dfrac{%s}{%s}$.''' % (
            tu0, mau0, tu0, mau0, tu0, mau0,
            c_tu_s, c_mau_s, tu0, c_tu_s, mau0, c_mau_s,
            p, q,
            p, tu0, c_tu_s, q, mau0, c_mau_s,
            p * tu0, p * c_tu_s, q * mau0, q * c_mau_s,
            q * mau0, p * tu0, p * c_tu_s, q * c_mau_s,
            mau_k, tu_k * scale, k,
            tu0, k, tu_moi, mau0, k, mau_moi,
            tu_moi, mau_moi
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
