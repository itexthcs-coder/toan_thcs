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

def bt_dang1_p1_b1_c5_hh6(self):
    # Dạng 1: Khái niệm hình có trục đối xứng và đường thẳng trục đối xứng
    dang = random.choice(['dinh_nghia', 'ten_goi', 'so_truc', 'chon_sai'])
    ten_d = random.choice(['d', 'm', 'a', '\\Delta'])
    ten_h = random.choice(['(H)', '(T)', '(M)', '(K)'])

    if dang == 'dinh_nghia':
        da = 'Hai phần đó chồng khít lên nhau'
        s = [
            'Hai phần đó có chu vi khác nhau',
            'Hai phần đó tạo thành hai hình vuông',
            'Hai phần đó không thể đặt trùng nhau',
            'Một phần luôn lớn gấp đôi phần còn lại'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Hình $%s$ được gọi là hình có trục đối xứng nếu có đường thẳng $%s$ chia hình thành hai phần mà khi gấp hình theo đường thẳng $%s$ thì:'
            % (ten_h, ten_d, ten_d)
        )
        loigiai = (
            'Theo định nghĩa trong bài học, hình $%s$ có trục đối xứng $%s$ khi đường thẳng $%s$ chia hình thành hai phần mà nếu gấp hình theo đường thẳng $%s$ thì hai phần đó chồng khít lên nhau.'
            % (ten_h, ten_d, ten_d, ten_d)
        )
    elif dang == 'ten_goi':
        da = 'Trục đối xứng của hình $%s$' % (ten_h)
        s = [
            'Tâm đối xứng của hình $%s$' % (ten_h),
            'Đường chéo chính của hình $%s$' % (ten_h),
            'Cạnh đáy của hình $%s$' % (ten_h),
            'Đường kính của hình $%s$' % (ten_h)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Nếu đường thẳng $%s$ chia hình $%s$ thành hai phần mà khi gấp theo $%s$, hai phần đó chồng khít lên nhau thì đường thẳng $%s$ được gọi là gì?'
            % (ten_d, ten_h, ten_d, ten_d)
        )
        loigiai = (
            'Đường thẳng $%s$ chia hình $%s$ thành hai phần chồng khít lên nhau khi gấp theo $%s$ được gọi là trục đối xứng của hình $%s$.'
            % (ten_d, ten_h, ten_d, ten_h)
        )
    elif dang == 'so_truc':
        da = 'Có thể không có trục đối xứng, có một hoặc nhiều (thậm chí vô số) trục đối xứng'
        s = [
            'Luôn có đúng một trục đối xứng duy nhất',
            'Luôn có ít nhất hai trục đối xứng trở lên',
            'Chỉ có thể có một hoặc hai trục đối xứng',
            'Luôn có vô số trục đối xứng'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = 'Nhận xét nào sau đây đúng về số trục đối xứng của một hình phẳng bất kì?'
        loigiai = (
            'Trong hình học phẳng, có hình không có trục đối xứng (như hình bình hành), có hình có $1$ trục đối xứng (như hình thang cân), có hình có nhiều trục đối xứng (như hình vuông có $4$ trục) hoặc vô số trục đối xứng (như hình tròn).'
        )
    else:
        da = 'Mọi hình phẳng đều có ít nhất một trục đối xứng'
        s = [
            'Mỗi hình có trục đối xứng có thể có nhiều hơn một trục đối xứng',
            'Khi gấp hình có trục đối xứng theo trục đối xứng, hai phần của hình chồng khít lên nhau',
            'Đường thẳng chia hình thành hai phần chồng khít lên nhau khi gấp theo nó là trục đối xứng của hình'
        ]
        das1, das2, das3 = s[0], s[1], s[2]
        noidungcauhoi = 'Phát biểu nào sau đây là SAI về hình có trục đối xứng?'
        loigiai = (
            'Không phải mọi hình phẳng đều có trục đối xứng (ví dụ tam giác có $3$ cạnh đôi một khác nhau hoặc hình bình hành nói chung không có trục đối xứng). Do đó khẳng định ``Mọi hình phẳng đều có ít nhất một trục đối xứng'' là sai.'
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
