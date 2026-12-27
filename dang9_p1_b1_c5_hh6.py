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

def bt_dang9_p1_b1_c5_hh6(self):
    # Dạng 9: Trục đối xứng của hình thang cân và hình bình hành
    dang = random.choice(['htc_so', 'htc_mota', 'hbh_so', 'so_sanh_htc_hbh'])
    ten_h = random.choice(['ABCD', 'MNPQ', 'EFGH'])
    a, b, c, d = ten_h[0], ten_h[1], ten_h[2], ten_h[3]

    if dang == 'htc_so':
        day_nho = random.choice([4, 5, 6])
        day_lon = day_nho + random.choice([2, 4, 6])
        da = '$1$'
        s = ['$0$', '$2$', '$4$', '$3$']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Hình thang cân $%s$ có độ dài hai đáy là $%s$ cm và $%s$ cm có bao nhiêu trục đối xứng?'
            % (ten_h, day_nho, day_lon)
        )
        loigiai = (
            'Hình thang cân có hai đáy không bằng nhau ($%s$ cm $\\neq %s$ cm) có đúng $1$ trục đối xứng là đường thẳng đi qua trung điểm hai đáy.'
            % (day_nho, day_lon)
        )
    elif dang == 'htc_mota':
        m = random.choice(['I', 'K'])
        n = random.choice(['J', 'L'])
        da = 'Đường thẳng đi qua trung điểm $%s$ và $%s$ của hai đáy $%s%s$ và $%s%s$' % (m, n, a, b, c, d)
        s = [
            'Đường thẳng chứa đường chéo $%s%s$' % (a, c),
            'Đường thẳng đi qua trung điểm hai cạnh bên $%s%s$ và $%s%s$' % (a, d, b, c),
            'Đường thẳng đi qua đỉnh $%s$ và vuông góc với đáy $%s%s$' % (a, c, d),
            'Hai đường thẳng chứa hai đường chéo $%s%s$ và $%s%s$' % (a, c, b, d)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho hình thang cân $%s$ có hai đáy $%s%s // %s%s$ ($%s%s < %s%s$). Gọi $%s, %s$ lần lượt là trung điểm của hai đáy $%s%s$ và $%s%s$. Trục đối xứng của hình thang cân $%s$ là:'
            % (ten_h, a, b, c, d, a, b, c, d, m, n, a, b, c, d, ten_h)
        )
        loigiai = (
            'Khi gấp hình thang cân $%s$ theo đường thẳng $%s%s$ đi qua trung điểm hai đáy $%s%s$ và $%s%s$, hai bên của hình thang cân chồng khít lên nhau. Vậy trục đối xứng là đường thẳng đi qua trung điểm $%s$ và $%s$ của hai đáy $%s%s$ và $%s%s$.'
            % (ten_h, m, n, a, b, c, d, m, n, a, b, c, d)
        )
    elif dang == 'hbh_so':
        c1, c2 = random.choice([(4, 7), (5, 8), (6, 9)])
        da = '$0$ (không có trục đối xứng)'
        s = ['$1$', '$2$', '$4$', 'Vô số']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho hình bình hành $%s$ có $%s%s = %s$ cm, $%s%s = %s$ cm và góc nhọn bằng $60^\\circ$. Hình bình hành $%s$ có bao nhiêu trục đối xứng?'
            % (ten_h, a, b, c1, b, c, c2, ten_h)
        )
        loigiai = (
            'Hình bình hành $%s$ không phải là hình chữ nhật (góc $60^\\circ \\neq 90^\\circ$) và cũng không phải hình thoi ($%s \\neq %s$). Khi gấp theo bất kì đường thẳng nào, hai phần của nó đều không chồng khít lên nhau. Vậy hình bình hành này không có trục đối xứng ($0$ trục).'
            % (ten_h, c1, c2)
        )
    else:
        da = 'Hình thang cân có trục đối xứng, còn hình bình hành nói chung không có trục đối xứng'
        s = [
            'Hình bình hành có $2$ trục đối xứng, còn hình thang cân không có trục đối xứng',
            'Cả hình thang cân và hình bình hành đều có đúng $1$ trục đối xứng',
            'Cả hình thang cân và hình bình hành đều có đúng $2$ trục đối xứng',
            'Hình bình hành có $1$ trục đối xứng, còn hình thang cân có $2$ trục đối xứng'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = 'Nhận định nào sau đây đúng khi nói về tính đối xứng trục của hình thang cân (hai đáy không bằng nhau) và hình bình hành (không có góc vuông, hai cạnh kề khác nhau)?'
        loigiai = (
            'Hình thang cân có hai đáy không bằng nhau có đúng $1$ trục đối xứng (đường thẳng đi qua trung điểm hai đáy), trong khi hình bình hành nói chung không có trục đối xứng.'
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
