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

def bt_dang11_p3_b1_c4_hh6(self):
    a = random.randint(10, 30)
    b = random.randint(2, min(7, a - 3))
    kieu = random.choice(['dien_tich', 'chu_vi'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(2.8,0)--(2.8,1.8)--(1.8,1.8)--(1.8,2.8)--(0,2.8)--cycle;\n'
        '\\draw[line width=1pt, dashed] (1.8,2.8)--(2.8,2.8)--(2.8,1.8);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    if kieu == 'dien_tich':
        dt = a * a - b * b
        kq_str = str(dt)
        noidungcauhoi = ('Từ một hình vuông lớn có cạnh bằng $%s\\text{ cm}$, người ta cắt bỏ ở một góc đi một hình vuông nhỏ có cạnh bằng $%s\\text{ cm}$ (phần nét đứt như hình vẽ). Diện tích phần hình còn lại (viền nét liền) bằng bao nhiêu xăng-ti-mét vuông?\n%s' % (a, b, tikz))
        loigiai = (
            'Diện tích hình vuông lớn là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Diện tích hình vuông nhỏ bị cắt bỏ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Diện tích phần hình còn lại là: $%s - %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Vậy đáp án là $%s$.' % (a, a, a * a, b, b, b * b, a * a, b * b, dt, kq_str)
        )
    else:
        cv = 4 * a
        kq_str = str(cv)
        noidungcauhoi = ('Từ một hình vuông lớn có cạnh bằng $%s\\text{ cm}$, người ta cắt bỏ ở một góc đi một hình vuông nhỏ có cạnh bằng $%s\\text{ cm}$ (phần nét đứt như hình vẽ). Chu vi của phần hình còn lại (viền nét liền) bằng bao nhiêu xăng-ti-mét?\n%s' % (a, b, tikz))
        loigiai = (
            'Khi cắt bỏ hình vuông nhỏ ở góc, hai đoạn nét đứt bị mất đi ở góc có tổng độ dài bằng đúng hai cạnh nét liền mới tạo thành bên trong góc khuyết.\\\\'
            'Do đó chu vi phần hình còn lại vẫn bằng chu vi hình vuông lớn ban đầu:\\\\'
            '$4 \\cdot %s = %s\\text{ (cm)}$.\\\\'
            'Vậy đáp án là $%s$.' % (a, cv, kq_str)
        )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
