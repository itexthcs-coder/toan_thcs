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

def bt_dang3_p1_b2_c5_hh6(self):
    # Dạng 3: Tâm đối xứng của hình bình hành và hình thoi
    dang = random.choice(['hbh_co', 'hbh_giao', 'thoi_giao', 'khac_biet'])
    ten = random.choice(['ABCD', 'MNPQ', 'EFGH'])
    d0, d1, d2, d3 = ten[0], ten[1], ten[2], ten[3]
    tam = random.choice(['O', 'I', 'K'])

    if dang == 'hbh_co':
        da = 'Hình bình hành $%s$ có tâm đối xứng là giao điểm $%s$ của hai đường chéo $%s%s$ và $%s%s$' % (ten, tam, d0, d2, d1, d3)
        s = [
            'Hình bình hành $%s$ không có tâm đối xứng' % (ten),
            'Hình bình hành $%s$ có tâm đối xứng là đỉnh $%s$' % (ten, d0),
            'Hình bình hành $%s$ có $2$ tâm đối xứng là $%s$ và $%s$' % (ten, d0, d2),
            'Hình bình hành $%s$ có tâm đối xứng là trung điểm cạnh $%s%s$' % (ten, d0, d1)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho hình bình hành $%s$ có hai đường chéo $%s%s$ và $%s%s$ cắt nhau tại $%s$. Khẳng định nào sau đây đúng?'
            % (ten, d0, d2, d1, d3, tam)
        )
        loigiai = (
            'Theo nhận xét trong bài học, tâm đối xứng của hình bình hành $%s$ là giao điểm $%s$ của hai đường chéo $%s%s$ và $%s%s$.'
            % (ten, tam, d0, d2, d1, d3)
        )
    elif dang == 'hbh_giao':
        da = 'Đỉnh $%s$ trùng khít với đỉnh $%s$, đỉnh $%s$ trùng khít với đỉnh $%s$' % (d0, d2, d1, d3)
        s = [
            'Đỉnh $%s$ trùng khít với đỉnh $%s$, đỉnh $%s$ trùng khít với đỉnh $%s$' % (d0, d1, d2, d3),
            'Đỉnh $%s$ trùng khít với đỉnh $%s$, đỉnh $%s$ trùng khít với đỉnh $%s$' % (d0, d3, d1, d2),
            'Chỉ có điểm $%s$ giữ nguyên, các đỉnh không trùng khít lên nhau' % (tam),
            'Hình thu được không chồng khít lên vị trí ban đầu'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Cho hình bình hành $%s$ có hai đường chéo $%s%s$ và $%s%s$ cắt nhau tại $%s$. Khi quay hình bình hành $%s$ một nửa vòng quanh điểm $%s$, điều gì xảy ra?'
            % (ten, d0, d2, d1, d3, tam, ten, tam)
        )
        loigiai = (
            'Vì $%s$ là giao điểm hai đường chéo (cũng là trung điểm mỗi đường chéo) nên khi quay hình bình hành một nửa vòng quanh $%s$, hai đầu mỗi đường chéo đổi chỗ cho nhau: $%s$ trùng với $%s$ và $%s$ trùng với $%s$.'
            % (tam, tam, d0, d2, d1, d3)
        )
    elif dang == 'thoi_giao':
        da = 'Giao điểm của hai đường chéo $%s%s$ và $%s%s$' % (d0, d2, d1, d3)
        s = [
            'Trung điểm của cạnh $%s%s$' % (d0, d1),
            'Giao điểm của đường thẳng nối trung điểm hai cạnh bên và cạnh $%s%s$' % (d0, d1),
            'Hình thoi chỉ có trục đối xứng, không có tâm đối xứng',
            'Đỉnh $%s$ của hình thoi' % (d0)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = ('Tâm đối xứng của hình thoi $%s$ là:' % (ten))
        loigiai = (
            'Theo nhận xét trong bài học, tâm đối xứng của hình thoi $%s$ là giao điểm của hai đường chéo $%s%s$ và $%s%s$.'
            % (ten, d0, d2, d1, d3)
        )
    else:
        da = 'Hình bình hành không có góc vuông và hai cạnh kề khác nhau thì có tâm đối xứng nhưng không có trục đối xứng'
        s = [
            'Hình bình hành luôn có cả tâm đối xứng và $2$ trục đối xứng',
            'Hình bình hành không có trục đối xứng nên cũng không có tâm đối xứng',
            'Hình thoi có $2$ trục đối xứng nhưng không có tâm đối xứng',
            'Hình thoi có $2$ tâm đối xứng là hai đường chéo'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = 'Nhận xét nào sau đây là ĐÚNG về tính đối xứng của hình bình hành và hình thoi?'
        loigiai = (
            'Hình bình hành (không vuông, hai cạnh kề không bằng nhau) không có trục đối xứng nào, nhưng vẫn có tâm đối xứng là giao điểm hai đường chéo.'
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
