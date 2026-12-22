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

def bt_dang13_p1_b1_c4_hh6(self):
    # Dạng 13: Tính độ dài đường chéo hoặc tổng độ dài các cạnh còn lại của hình vuông
    ten_hv = random.choice(['ABCD', 'MNPQ', 'EFGH', 'IKLM'])
    d1, d2, d3, d4 = ten_hv[0], ten_hv[1], ten_hv[2], ten_hv[3]
    dang = random.choice(['duong_cheo', 'ba_canh_con_lai'])

    if dang == 'duong_cheo':
        d = random.randint(4, 20)
        hoi_tong = random.choice([True, False])
        if hoi_tong:
            ans = 2 * d
            da = '$%s\\text{ cm}$' % str(ans)
            pool = list(dict.fromkeys([v for v in [d, 3 * d, 4 * d, d + 2, ans + 4] if v > 0 and v != ans]))
            s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(pool, 3)]
            noidungcauhoi = ('Cho hình vuông $%s$ có đường chéo $%s%s = %s\\text{ cm}$. Tổng độ dài hai đường chéo $%s%s + %s%s$ bằng:' % (ten_hv, d1, d3, d, d1, d3, d2, d4))
            loigiai = (
                'Trong hình vuông $%s$, hai đường chéo bằng nhau nên $%s%s = %s%s = %s\\text{ cm}$.\\\\'
                'Vậy $%s%s + %s%s = %s + %s = %s\\text{ (cm)}$.' % (ten_hv, d2, d4, d1, d3, d, d1, d3, d2, d4, d, d, ans)
            )
        else:
            da = '$%s\\text{ cm}$' % str(d)
            pool = list(dict.fromkeys([v for v in [2 * d, d + 2, d - 2, 4 * d, d + 3] if v > 0 and v != d]))
            s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(pool, 3)]
            noidungcauhoi = ('Cho hình vuông $%s$ có độ dài đường chéo $%s%s = %s\\text{ cm}$. Độ dài đường chéo $%s%s$ là:' % (ten_hv, d1, d3, d, d2, d4))
            loigiai = (
                'Trong hình vuông $%s$, hai đường chéo bằng nhau nên $%s%s = %s%s = %s\\text{ cm}$.' % (ten_hv, d2, d4, d1, d3, d)
            )
    else:
        a = random.randint(3, 15)
        ans = 3 * a
        da = '$%s\\text{ cm}$' % str(ans)
        pool = list(dict.fromkeys([v for v in [a, 2 * a, 4 * a, ans + 3, ans - 2] if v > 0 and v != ans]))
        s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(pool, 3)]
        noidungcauhoi = ('Cho hình vuông $%s$ có độ dài cạnh $%s%s = %s\\text{ cm}$. Tổng độ dài ba cạnh $%s%s + %s%s + %s%s$ bằng:' % (ten_hv, d1, d2, a, d2, d3, d3, d4, d4, d1))
        loigiai = (
            'Trong hình vuông $%s$, bốn cạnh bằng nhau nên $%s%s = %s%s = %s%s = %s%s = %s\\text{ cm}$.\\\\'
            'Vậy $%s%s + %s%s + %s%s = %s + %s + %s = %s\\text{ (cm)}$.'
            % (ten_hv, d1, d2, d2, d3, d3, d4, d4, d1, a, d2, d3, d3, d4, d4, d1, a, a, a, ans)
        )

    list_1 = ['\\True ' + da] + s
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
