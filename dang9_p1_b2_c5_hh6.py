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

def bt_dang9_p1_b2_c5_hh6(self):
    # Dạng 9: Nhận biết chữ cái in hoa có tâm đối xứng (theo Luyện tập 1b B22.pdf)
    co_tam = ['H', 'I', 'N', 'O', 'S', 'X', 'Z']
    khong_tam = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'J', 'K', 'L', 'M', 'P', 'Q', 'R', 'T', 'U', 'V', 'W', 'Y']
    dang = random.choice(['tim_co', 'tim_khong', 'chon_nhom'])

    if dang == 'tim_co':
        c_t = random.choice(co_tam)
        c_f = random.sample(khong_tam, 3)
        da = 'Chữ cái $%s$' % (c_t)
        das1, das2, das3 = 'Chữ cái $%s$' % (c_f[0]), 'Chữ cái $%s$' % (c_f[1]), 'Chữ cái $%s$' % (c_f[2])
        noidungcauhoi = 'Xét các chữ cái in hoa viết theo nét cân đối đều nhau, chữ cái nào sau đây CÓ tâm đối xứng?'
        loigiai = (
            'Khi quay chữ cái $%s$ một nửa vòng ($180^\\circ$) quanh điểm chính giữa của nó, ta thu được chữ $%s$ chồng khít với chính nó ban đầu. Các chữ $%s, %s, %s$ không có tính chất này.'
            % (c_t, c_t, c_f[0], c_f[1], c_f[2])
        )
    elif dang == 'tim_khong':
        c_t = random.choice(khong_tam)
        c_f = random.sample(co_tam, 3)
        da = 'Chữ cái $%s$' % (c_t)
        das1, das2, das3 = 'Chữ cái $%s$' % (c_f[0]), 'Chữ cái $%s$' % (c_f[1]), 'Chữ cái $%s$' % (c_f[2])
        noidungcauhoi = 'Xét các chữ cái in hoa viết theo nét cân đối đều nhau, chữ cái nào sau đây KHÔNG có tâm đối xứng?'
        loigiai = (
            'Các chữ cái $%s, %s, %s$ đều có tâm đối xứng. Riêng chữ cái $%s$ khi quay nửa vòng quanh điểm giữa bị đảo chiều nên không chồng khít lên chính nó.'
            % (c_f[0], c_f[1], c_f[2], c_t)
        )
    else:
        g_t = random.sample(co_tam, 3)
        g_f1 = random.sample(co_tam, 2) + random.sample(khong_tam, 1)
        g_f2 = random.sample(co_tam, 1) + random.sample(khong_tam, 2)
        g_f3 = random.sample(khong_tam, 3)
        random.shuffle(g_f1)
        random.shuffle(g_f2)
        da = '$%s$, $%s$, $%s$' % (g_t[0], g_t[1], g_t[2])
        das1 = '$%s$, $%s$, $%s$' % (g_f1[0], g_f1[1], g_f1[2])
        das2 = '$%s$, $%s$, $%s$' % (g_f2[0], g_f2[1], g_f2[2])
        das3 = '$%s$, $%s$, $%s$' % (g_f3[0], g_f3[1], g_f3[2])
        noidungcauhoi = 'Nhóm chữ cái in hoa (viết theo nét cân đối) nào sau đây mà TẤT CẢ các chữ cái đều có tâm đối xứng?'
        loigiai = (
            'Cả ba chữ cái $%s, %s, %s$ đều có tâm đối xứng (thuộc tập các chữ $H, I, N, O, S, X, Z$). Ba nhóm còn lại đều chứa ít nhất một chữ cái không có tâm đối xứng.'
            % (g_t[0], g_t[1], g_t[2])
        )

    list_1 = ['\\True ' + str(da), str(das1), str(das2), str(das3)]
    random.shuffle(list_1)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(list_1[0]) + '}\n' +
        '{' + str(list_1[1]) + '}\n' +
        '{' + str(list_1[2]) + '}\n' +
        '{' + str(list_1[3]) + '}\n' +
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
