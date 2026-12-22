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

def bt_dang19_p1_b1_c4_hh6(self):
    # Dạng 19: Cắt và ghép hình vuông, tam giác đều, hình lục giác đều
    dang = random.choice(['cat_hv', 'ghep_lg'])

    if dang == 'cat_hv':
        a = random.choice([4, 6, 8, 10, 12])
        dt_lon = a * a
        dt_nho = dt_lon // 2
        da = '$%s\\text{ cm}^2$' % str(dt_nho)
        pool = list(dict.fromkeys([v for v in [dt_lon, dt_lon // 4, dt_nho + 4, 2 * dt_lon, a, dt_nho + 8] if v > 0 and v != dt_nho]))
        s = ['$%s\\text{ cm}^2$' % str(x) for x in random.sample(pool, 3)]
        noidungcauhoi = (
            'Cắt một hình vuông có cạnh bằng $%s\\text{ cm}$ theo hai đường chéo thành bốn tam giác bằng nhau rồi ghép lại thành hai hình vuông nhỏ giống nhau. Diện tích của mỗi hình vuông nhỏ bằng:'
            % (a)
        )
        loigiai = (
            'Diện tích hình vuông ban đầu là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Khi cắt hình vuông đó thành bốn phần bằng nhau rồi ghép thành hai hình vuông nhỏ giống nhau thì diện tích mỗi hình vuông nhỏ bằng một nửa diện tích hình vuông ban đầu:\\\\'
            '$%s : 2 = %s\\text{ (cm}^2\\text{)}$.' % (a, a, dt_lon, dt_lon, dt_nho)
        )
    else:
        a = random.randint(2, 10)
        cv_tgd = 3 * a
        cv_lgd = 6 * a
        da = '$%s\\text{ cm}$' % str(cv_lgd)
        pool = list(dict.fromkeys([v for v in [6 * cv_tgd, 3 * a, 12 * a, 4 * a, cv_lgd + 6] if v > 0 and v != cv_lgd]))
        s = ['$%s\\text{ cm}$' % str(x) for x in random.sample(pool, 3)]
        noidungcauhoi = (
            'Ghép $6$ hình tam giác đều giống nhau, mỗi hình tam giác đều có chu vi bằng $%s\\text{ cm}$, để tạo thành một hình lục giác đều. Chu vi của hình lục giác đều tạo thành là:'
            % (cv_tgd)
        )
        loigiai = (
            'Độ dài cạnh của mỗi hình tam giác đều là: $%s : 3 = %s\\text{ (cm)}$.\\\\'
            'Hình lục giác đều được ghép thành có cạnh bằng cạnh của tam giác đều, tức là bằng $%s\\text{ cm}$.\\\\'
            'Chu vi hình lục giác đều là: $6 \\cdot %s = %s\\text{ (cm)}$.' % (cv_tgd, a, a, a, cv_lgd)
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
