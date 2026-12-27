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

def bt_dang6_p1_b2_c5_hh6(self):
    # Dạng 6: Nhận biết các hình phẳng cơ bản có hoặc không có tâm đối xứng
    co_tam = [
        'Hình bình hành',
        'Hình thoi',
        'Hình chữ nhật',
        'Hình vuông',
        'Hình lục giác đều',
        'Hình tròn',
        'Đoạn thẳng'
    ]
    khong_tam = [
        'Hình tam giác đều',
        'Hình tam giác cân (không đều)',
        'Hình thang cân (hai đáy không bằng nhau)',
        'Hình thang vuông',
        'Hình ngũ giác đều',
        'Góc nhọn'
    ]
    dang = random.choice(['tim_khong', 'tim_co', 'nhom_khong'])

    if dang == 'tim_khong':
        h_true = random.choice(khong_tam)
        h_f = random.sample(co_tam, 3)
        da = h_true
        das1, das2, das3 = h_f[0], h_f[1], h_f[2]
        noidungcauhoi = 'Trong các hình phẳng sau đây, hình nào KHÔNG có tâm đối xứng?'
        loigiai = (
            'Các hình %s, %s, %s đều là hình có tâm đối xứng. Riêng %s không có điểm nào mà khi quay nửa vòng quanh điểm đó hình thu được chồng khít với chính nó.'
            % (h_f[0].lower(), h_f[1].lower(), h_f[2].lower(), h_true.lower())
        )
    elif dang == 'tim_co':
        h_true = random.choice(co_tam)
        h_f = random.sample(khong_tam, 3)
        da = h_true
        das1, das2, das3 = h_f[0], h_f[1], h_f[2]
        noidungcauhoi = 'Trong các hình phẳng sau đây, hình nào CÓ tâm đối xứng?'
        loigiai = (
            '%s là hình có tâm đối xứng. Các hình còn lại (%s, %s, %s) đều không có tâm đối xứng.'
            % (h_true, h_f[0].lower(), h_f[1].lower(), h_f[2].lower())
        )
    else:
        g_true = random.sample(khong_tam, 2)
        g_f1 = [random.choice(co_tam), random.choice(khong_tam)]
        g_f2 = random.sample(co_tam, 2)
        g_f3 = [random.choice(khong_tam), random.choice(co_tam)]
        da = '%s và %s' % (g_true[0], g_true[1].lower())
        das1 = '%s và %s' % (g_f1[0], g_f1[1].lower())
        das2 = '%s và %s' % (g_f2[0], g_f2[1].lower())
        das3 = '%s và %s' % (g_f3[0], g_f3[1].lower())
        noidungcauhoi = 'Cặp hình nào sau đây gồm hai hình đều KHÔNG có tâm đối xứng?'
        loigiai = (
            'Cả %s và %s đều không có tâm đối xứng (khi quay nửa vòng quanh bất kì điểm nào cũng không chồng khít lên chính nó). Ba cặp còn lại đều chứa ít nhất một hình có tâm đối xứng.'
            % (g_true[0].lower(), g_true[1].lower())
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
