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

def bt_dang2_p1_b2_c5_hh6(self):
    # Dạng 2: Tâm đối xứng của đoạn thẳng và đường tròn
    dang = random.choice(['doan_thang_mota', 'doan_thang_diem', 'duong_tron_mota', 'duong_tron_so'])

    if dang == 'doan_thang_mota':
        seg = random.choice(['AB', 'MN', 'PQ', 'CD'])
        da = 'Trung điểm của đoạn thẳng $%s$' % (seg)
        s = [
            'Điểm đầu mút $%s$ của đoạn thẳng' % (seg[0]),
            'Điểm đầu mút $%s$ của đoạn thẳng' % (seg[1]),
            'Mọi điểm nằm trên đoạn thẳng $%s$' % (seg),
            'Đoạn thẳng $%s$ không có tâm đối xứng' % (seg)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Đoạn thẳng $%s$ là hình có tâm đối xứng. Tâm đối xứng của đoạn thẳng $%s$ là:' % (seg, seg))
        loigiai = (
            'Khi quay đoạn thẳng $%s$ một nửa vòng quanh trung điểm của nó, hai đầu mút $%s$ và $%s$ đổi chỗ cho nhau nên đoạn thẳng chồng khít với chính nó. Vậy tâm đối xứng của đoạn thẳng $%s$ là trung điểm của nó.'
            % (seg, seg[0], seg[1], seg)
        )
    elif dang == 'doan_thang_diem':
        seg = random.choice(['AB', 'CD', 'EF'])
        a, b = seg[0], seg[1]
        d_tam = random.choice(['I', 'M', 'O'])
        d_khac = random.choice(['H', 'K', 'P'])
        len_nua = random.choice([3, 4, 5, 6])
        da = 'Điểm $%s$' % (d_tam)
        s = [
            'Điểm $%s$' % (a),
            'Điểm $%s$' % (b),
            'Điểm $%s$' % (d_khac),
            'Không có điểm nào'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho đoạn thẳng $%s$ có độ dài $%s\\text{ cm}$. Trên đoạn thẳng $%s$, lấy điểm $%s$ sao cho $%s%s = %s\\text{ cm}$ và điểm $%s$ sao cho $%s%s = %s\\text{ cm}$. Điểm nào là tâm đối xứng của đoạn thẳng $%s$?'
            % (seg, 2 * len_nua, seg, d_tam, a, d_tam, len_nua, d_khac, a, d_khac, len_nua - 1, seg)
        )
        loigiai = (
            'Vì $%s$ nằm trên đoạn $%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm} = \\dfrac{%s}{2}$ nên $%s$ là trung điểm của $%s$. Do đó điểm $%s$ là tâm đối xứng của đoạn thẳng $%s$.'
            % (d_tam, seg, 2 * len_nua, a, d_tam, len_nua, 2 * len_nua, d_tam, seg, d_tam, seg)
        )
    elif dang == 'duong_tron_mota':
        tam = random.choice(['O', 'I', 'K', 'M'])
        r = random.choice([3, 4, 5, 6, 8])
        da = 'Tâm $%s$ của hình tròn' % (tam)
        s = [
            'Một điểm bất kì nằm trên đường tròn tâm $%s$' % (tam),
            'Trung điểm của một bán kính bất kì',
            'Mọi điểm nằm bên trong hình tròn tâm $%s$' % (tam),
            'Hình tròn có vô số tâm đối xứng'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Tâm đối xứng của hình tròn tâm $%s$ bán kính $%s\\text{ cm}$ là:' % (tam, r))
        loigiai = (
            'Khi quay hình tròn một nửa vòng quanh tâm $%s$, hình tròn thu được luôn chồng khít với chính nó. Vậy tâm đối xứng của hình tròn là tâm $%s$.'
            % (tam, tam)
        )
    else:
        tam = random.choice(['O', 'I', 'C'])
        da = '$1$'
        s = ['$2$', '$4$', '$0$', 'Vô số']
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Hình tròn tâm $%s$ có bao nhiêu tâm đối xứng?' % (tam))
        loigiai = (
            'Hình tròn tâm $%s$ có vô số trục đối xứng (mỗi đường thẳng qua $%s$), nhưng chỉ có duy nhất $1$ tâm đối xứng là tâm $%s$ của hình tròn.'
            % (tam, tam, tam)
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
