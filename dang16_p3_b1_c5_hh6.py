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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D

def bt_dang16_p3_b1_c5_hh6(self):
    # Dạng 16: Bài toán thực tế gấp đôi giấy cắt chữ cái đối xứng (theo B21.pdf trang 101)
    # Chuan bi manh giay hcn 3 x 5 -> gap doi thanh 1.5 x 5; tong dien tich to giay lon L x W cat duoc bao nhieu manh hcn?
    rong_manh = random.choice([3, 4])
    cao_manh = random.choice([5, 6])
    k1 = random.choice([4, 5, 6, 7])
    k2 = random.choice([3, 4, 5])
    L = k1 * rong_manh
    W = k2 * cao_manh
    so_chu = k1 * k2
    kq_str = str(so_chu)

    noidungcauhoi = (
        'Thực hành cắt chữ cái đối xứng bằng cách gấp đôi tờ giấy (như hướng dẫn trong bài học), mỗi chữ cái $A$ cần một mảnh giấy hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ để gấp đôi dọc theo trục đối xứng rồi cắt. Từ một tờ giấy màu lớn hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, cô giáo có thể chia được tối đa bao nhiêu mảnh giấy kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ (xếp các cạnh tương ứng song song nhau) để phát cho học sinh cắt chữ $A$?'
        % (rong_manh, cao_manh, L, W, rong_manh, cao_manh)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Chia cạnh $%s\\text{ cm}$ của tờ giấy lớn theo kích thước $%s\\text{ cm}$ được: $%s : %s = %s$ (phần).\\\\'
        'Chia cạnh $%s\\text{ cm}$ của tờ giấy lớn theo kích thước $%s\\text{ cm}$ được: $%s : %s = %s$ (phần).\\\\'
        'Số mảnh giấy chia được tối đa là: $%s \\cdot %s = %s$ (mảnh).\\\\'
        'Vậy đáp án là $%s$.'
        % (L, rong_manh, L, rong_manh, k1, W, cao_manh, W, cao_manh, k2, k1, k2, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
