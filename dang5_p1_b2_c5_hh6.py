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

def bt_dang5_p1_b2_c5_hh6(self):
    # Dạng 5: Tâm đối xứng của hình lục giác đều
    dang = random.choice(['mota', 'quay_nua_vong', 'so_truc_tam', 'chon_sai'])
    ten = random.choice(['ABCDEF', 'MNPQRS', 'GHIKLM'])
    p0, p1, p2, p3, p4, p5 = ten[0], ten[1], ten[2], ten[3], ten[4], ten[5]
    tam = random.choice(['O', 'I'])

    if dang == 'mota':
        da = 'Giao điểm của các đường chéo chính $%s%s, %s%s, %s%s$' % (p0, p3, p1, p4, p2, p5)
        s = [
            'Giao điểm của hai đường chéo phụ $%s%s$ và $%s%s$' % (p0, p2, p1, p3),
            'Trung điểm của cạnh $%s%s$' % (p0, p1),
            'Đỉnh $%s$ của hình lục giác đều' % (p0),
            'Hình lục giác đều không có tâm đối xứng'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Tâm đối xứng của hình lục giác đều $%s$ là:' % (ten))
        loigiai = (
            'Theo nhận xét trong bài học, tâm đối xứng của hình lục giác đều $%s$ là giao điểm của các đường chéo chính $%s%s, %s%s, %s%s$.'
            % (ten, p0, p3, p1, p4, p2, p5)
        )
    elif dang == 'quay_nua_vong':
        cap_chinh = random.choice([(p0, p3), (p1, p4), (p2, p5)])
        da = 'Đỉnh $%s$' % (cap_chinh[1])
        others = [c for c in [p0, p1, p2, p3, p4, p5] if c not in cap_chinh]
        w = random.sample(others, 3)
        das1, das2, das3 = 'Đỉnh $%s$' % (w[0]), 'Đỉnh $%s$' % (w[1]), 'Đỉnh $%s$' % (w[2])
        noidungcauhoi = (
            'Cho hình lục giác đều $%s$ có tâm đối xứng $%s$ là giao điểm các đường chéo chính. Khi quay hình lục giác đều một nửa vòng quanh điểm $%s$, đỉnh $%s$ chồng khít lên đỉnh nào?'
            % (ten, tam, tam, cap_chinh[0])
        )
        loigiai = (
            'Đoạn thẳng $%s%s$ là một đường chéo chính đi qua tâm đối xứng $%s$ (và $%s$ là trung điểm của $%s%s$). Do đó khi quay nửa vòng quanh $%s$, đỉnh $%s$ chồng khít lên đỉnh $%s$.'
            % (cap_chinh[0], cap_chinh[1], tam, tam, cap_chinh[0], cap_chinh[1], tam, cap_chinh[0], cap_chinh[1])
        )
    elif dang == 'so_truc_tam':
        a = random.choice([3, 4, 5, 6])
        da = '$6$ trục đối xứng và $1$ tâm đối xứng'
        s = [
            '$3$ trục đối xứng và $1$ tâm đối xứng',
            '$6$ trục đối xứng và $3$ tâm đối xứng',
            '$6$ trục đối xứng và không có tâm đối xứng',
            '$3$ trục đối xứng và $3$ tâm đối xứng'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Hình lục giác đều $%s$ cạnh $%s\\text{ cm}$ có bao nhiêu trục đối xứng và bao nhiêu tâm đối xứng?' % (ten, a))
        loigiai = (
            'Hình lục giác đều $%s$ có $6$ trục đối xứng ($3$ đường chéo chính và $3$ đường đi qua trung điểm cặp cạnh đối diện) và có đúng $1$ tâm đối xứng (giao điểm các đường chéo chính).'
            % (ten)
        )
    else:
        da = 'Hình lục giác đều $%s$ có $6$ tâm đối xứng ứng với $6$ đỉnh của nó' % (ten)
        s = [
            'Hình lục giác đều $%s$ có tâm đối xứng là giao điểm của các đường chéo chính' % (ten),
            'Khi quay nửa vòng quanh tâm đối xứng, hình lục giác đều $%s$ chồng khít lên chính nó' % (ten),
            'Giao điểm các đường chéo chính đồng thời là giao điểm của $6$ trục đối xứng của lục giác đều $%s$' % (ten)
        ]
        das1, das2, das3 = s[0], s[1], s[2]
        noidungcauhoi = ('Phát biểu nào sau đây là SAI về hình lục giác đều $%s$?' % (ten))
        loigiai = (
            'Hình lục giác đều $%s$ chỉ có duy nhất $1$ tâm đối xứng là giao điểm các đường chéo chính, không phải $6$ tâm đối xứng.'
            % (ten)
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
