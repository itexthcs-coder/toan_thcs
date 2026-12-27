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

def bt_dang7_p3_b1_c5_hh6(self):
    # Dạng 7: Tìm diện tích hình chữ nhật ban đầu từ hai lần gấp đôi theo hai trục đối xứng
    # Nua chieu rong b_nua (1.5..4.5) va nua chieu dai a_nua = b_nua + h
    # Chon a_nua, b_nua sao cho sau khi gap 2 lan -> hcn nho co chu vi p_nho va hieu hai canh h
    b_nua = random.choice([2, 3, 4, 5])
    h = random.choice([1, 2, 3])
    a_nua = b_nua + h
    p_nho = 2 * (a_nua + b_nua)
    cd = 2 * a_nua
    cr = 2 * b_nua
    dt_to = cd * cr
    kq_str = str(dt_to)

    noidungcauhoi = (
        'Cho một tờ giấy hình chữ nhật $ABCD$ ($AB > AD$). Lần thứ nhất gấp đôi tờ giấy theo trục đối xứng đi qua trung điểm của $AB$ và $CD$, lần thứ hai tiếp tục gấp đôi theo trục đối xứng đi qua trung điểm của $AD$ và $BC$ để thu được một hình chữ nhật nhỏ bốn lớp có chu vi bằng $%s\\text{ cm}$ và chiều dài hơn chiều rộng là $%s\\text{ cm}$. Diện tích tờ giấy hình chữ nhật $ABCD$ ban đầu bằng bao nhiêu xăng-ti-mét vuông?'
        % (p_nho, h)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Nửa chu vi hình chữ nhật nhỏ sau hai lần gấp đôi là: $%s : 2 = %s\\text{ (cm)}$.\\\\'
        'Chiều dài của hình chữ nhật nhỏ là: $(%s + %s) : 2 = %s\\text{ (cm)}$.\\\\'
        'Chiều rộng của hình chữ nhật nhỏ là: $%s - %s = %s\\text{ (cm)}$.\\\\'
        'Do mỗi lần gấp đôi theo trục đối xứng làm kích thước tương ứng giảm đi một nửa, nên kích thước tờ giấy $ABCD$ ban đầu là:\\\\'
        'Chiều dài $AB = 2 \\cdot %s = %s\\text{ (cm)}$, chiều rộng $AD = 2 \\cdot %s = %s\\text{ (cm)}$.\\\\'
        'Diện tích hình chữ nhật $ABCD$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (p_nho, p_nho // 2, p_nho // 2, h, a_nua, p_nho // 2, a_nua, b_nua, a_nua, cd, b_nua, cr, cd, cr, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
