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

def bt_dang19_p3_b1_c6_ds6(self):
    # Dạng 19: Bài toán thực tế quyên góp sách lớp học (thêm m quyển truyện để đạt tỉ lệ phân số p/q)
    p = random.choice([2, 3])
    q = random.choice([5, 7, 8, 9])
    while math.gcd(p, q) != 1:
        q = 7
    k = random.choice([8, 9, 10, 12])
    toan = p * k
    tot_new = q * k
    add_truyen = random.choice([6, 8, 9, 10])
    tot_old = tot_new - add_truyen
    van = random.choice([8, 10, 12])
    while toan + van + 4 > tot_old:
        add_truyen = 6
        tot_old = tot_new - add_truyen
        van = 6
    truyen_old = tot_old - toan - van
    kq_str = str(add_truyen)

    noidungcauhoi = ('Trong phong trào quyên góp sách, lớp $6A$ thu được tổng cộng $%s$ quyển sách, gồm $%s$ quyển sách Toán, $%s$ quyển sách Ngữ văn và số còn lại là truyện thiếu nhi. Hỏi lớp $6A$ cần quyên góp thêm bao nhiêu quyển truyện thiếu nhi nữa để số sách Toán chiếm đúng $\\dfrac{%s}{%s}$ tổng số sách của cả lớp?' % (tot_old, toan, van, p, q))
    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = ('Gọi số quyển truyện thiếu nhi cần quyên góp thêm là $m$ ($m \\in \\mathbb{N}^*$). Khi đó số sách Toán vẫn là $%s$ quyển, còn tổng số sách mới là $%s + m$ (quyển).\\\\Theo đề bài ta có: $\\dfrac{%s}{%s + m} = \\dfrac{%s}{%s}$.\\\\Áp dụng quy tắc bằng nhau của hai phân số:\\\\$%s \\cdot (%s + m) = %s \\cdot %s = %s \\Rightarrow %s + m = \\dfrac{%s}{%s} = %s$.\\\\Suy ra $m = %s - %s = %s$ (quyển).\\\\Vậy đáp án là $%s$.' % (toan, tot_old, toan, tot_old, p, q, p, tot_old, toan, q, toan * q, tot_old, toan * q, p, tot_new, tot_new, tot_old, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
