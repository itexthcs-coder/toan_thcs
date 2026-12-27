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

def bt_dang3_p1_b1_c5_hh6(self):
    # Dạng 3: Trục đối xứng của đoạn thẳng và góc
    dang = random.choice(['doan_thang_mota', 'doan_thang_diem', 'goc_mota', 'goc_phangiac'])
    if dang == 'doan_thang_mota':
        seg = random.choice(['AB', 'MN', 'PQ', 'CD'])
        da = 'Đường thẳng đi qua trung điểm của đoạn thẳng $%s$ và vuông góc với $%s$' % (seg, seg)
        s = [
            'Đường thẳng đi qua điểm $%s$ và vuông góc với $%s$' % (seg[0], seg),
            'Đường thẳng bất kì cắt đoạn thẳng $%s$ tại một điểm' % (seg),
            'Đường thẳng đi qua trung điểm của $%s$ nhưng không vuông góc với $%s$' % (seg, seg),
            'Đường thẳng song song và không trùng với đoạn thẳng $%s$' % (seg)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Trong các đường thẳng sau, đường thẳng nào là một trục đối xứng của đoạn thẳng $%s$?' % (seg))
        loigiai = (
            'Khi gấp đôi đoạn thẳng $%s$ sao cho hai đầu mút $%s$ và $%s$ trùng khít nhau, nếp gấp là đường thẳng đi qua trung điểm của $%s$ và vuông góc với $%s$. Đó là một trục đối xứng của đoạn thẳng $%s$.'
            % (seg, seg[0], seg[1], seg, seg, seg)
        )
    elif dang == 'doan_thang_diem':
        seg = random.choice(['AB', 'CD', 'EF'])
        trung_diem = random.choice(['I', 'M', 'O', 'H'])
        ten_d = random.choice(['d', 'a', 'm'])
        da = 'Đường thẳng $%s$ là một trục đối xứng của đoạn thẳng $%s$' % (ten_d, seg)
        s = [
            'Đường thẳng $%s$ không phải là trục đối xứng của đoạn thẳng $%s$' % (ten_d, seg),
            'Đoạn thẳng $%s$ chỉ có hai đầu mút trùng nhau khi cắt tại $%s$' % (seg, trung_diem),
            'Mọi đường thẳng đi qua $%s$ đều là trục đối xứng của $%s$' % (trung_diem, seg),
            'Đường thẳng đi qua $%s$ và vuông góc với $%s$ mới là trục đối xứng' % (seg[0], seg)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho đoạn thẳng $%s$ có $%s$ là trung điểm và đường thẳng $%s$ đi qua $%s$, vuông góc với $%s$. Khẳng định nào sau đây đúng?'
            % (seg, trung_diem, ten_d, trung_diem, seg)
        )
        loigiai = (
            'Vì đường thẳng $%s$ đi qua trung điểm $%s$ của đoạn thẳng $%s$ và vuông góc với $%s$ nên khi gấp đoạn thẳng theo $%s$, hai đầu $%s$ và $%s$ trùng nhau. Vậy $%s$ là một trục đối xứng của đoạn thẳng $%s$.'
            % (ten_d, trung_diem, seg, seg, ten_d, seg[0], seg[1], ten_d, seg)
        )
    elif dang == 'goc_mota':
        goc = random.choice(['xOy', 'mOn', 'aOb', 'uIv'])
        da = 'Đường thẳng chứa tia phân giác của góc $\\widehat{%s}$' % (goc)
        s = [
            'Đường thẳng chứa cạnh $%s%s$ của góc' % (goc[1], goc[0]),
            'Đường thẳng vuông góc với cạnh $%s%s$ tại $%s$' % (goc[1], goc[2], goc[1]),
            'Đường thẳng bất kì đi qua đỉnh $%s$' % (goc[1]),
            'Đường thẳng song song với cạnh $%s%s$' % (goc[1], goc[0])
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Cho góc $\\widehat{%s}$ khác góc bẹt. Trục đối xứng của góc $\\widehat{%s}$ là:' % (goc, goc))
        loigiai = (
            'Khi gấp góc $\\widehat{%s}$ theo tia phân giác, hai cạnh $%s%s$ và $%s%s$ chồng khít lên nhau. Vì vậy, đường thẳng chứa tia phân giác của góc $\\widehat{%s}$ là trục đối xứng của góc đó.'
            % (goc, goc[1], goc[0], goc[1], goc[2], goc)
        )
    else:
        alpha = random.choice([50, 60, 70, 80, 100, 120])
        goc = random.choice(['xOy', 'mOn', 'aOb'])
        tia_pg = random.choice(['Oz', 'Ot', 'Oc'])
        da = 'Đường thẳng chứa tia $%s$' % (tia_pg)
        s = [
            'Đường thẳng chứa tia $%s%s$' % (goc[1], goc[0]),
            'Đường thẳng chứa tia $%s%s$' % (goc[1], goc[2]),
            'Đường thẳng vuông góc với tia $%s$ tại $%s$' % (tia_pg, goc[1]),
            'Góc $\\widehat{%s}$ không có trục đối xứng' % (goc)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho góc $\\widehat{%s} = %s^\\circ$ có $%s$ là tia phân giác. Đường thẳng nào sau đây là trục đối xứng của góc $\\widehat{%s}$?'
            % (goc, alpha, tia_pg, goc)
        )
        loigiai = (
            'Vì $%s$ là tia phân giác của $\\widehat{%s}$ nên khi gấp theo đường thẳng chứa tia $%s$, hai cạnh của góc chồng khít lên nhau. Vậy đường thẳng chứa tia $%s$ là trục đối xứng của góc $\\widehat{%s}$.'
            % (tia_pg, goc, tia_pg, tia_pg, goc)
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
