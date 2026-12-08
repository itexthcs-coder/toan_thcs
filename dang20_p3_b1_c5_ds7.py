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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP
def bt_dang20_p3_b1_c5_ds7(self):
    # Dạng 20: Ứng dụng đánh giá sai lệch khảo sát y tế cộng đồng theo tầng độ tuổi
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n_tre = 1000
        n_trung = 2200
        n_gia = 800
        tong_dan = n_tre + n_trung + n_gia

        p_tre = random.choice([1, 2])
        p_trung = random.choice([15, 20])
        p_gia = random.choice([50, 55, 60])
        so_kham_gia = 200
        so_benh_gia_mau = so_kham_gia * p_gia // 100

        benh_tre = n_tre * p_tre // 100
        benh_trung = n_trung * p_trung // 100
        benh_gia = n_gia * p_gia // 100
        tong_benh = benh_tre + benh_trung + benh_gia

        ti_le_thuc_dec = (Decimal(tong_benh * 100) / Decimal(tong_dan)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        do_lech_dec = Decimal(p_gia) - ti_le_thuc_dec
        ti_le_thuc_str = str(ti_le_thuc_dec).replace('.', ',')
        kq_str = str(do_lech_dec).replace('.', ',')

        noidungcauhoi = (
            '''Một phường có $4\\,000$ người dân, chia thành $3$ nhóm tuổi: Dưới $18$ tuổi ($1\\,000$ người), Từ $18$ đến $60$ tuổi ($2\\,200$ người) và Trên $60$ tuổi ($800$ người). Một đoàn y tế thực hiện khảo sát tỉ lệ mắc bệnh tăng huyết áp bằng cách chỉ khám ngẫu nhiên cho $200$ người thuộc nhóm Trên $60$ tuổi và ghi nhận có $%s$ người mắc bệnh, từ đó kết luận tỉ lệ mắc bệnh của toàn phường là $%s\\%%$. Thực tế, tỉ lệ mắc bệnh ở nhóm Dưới $18$ tuổi là $%s\\%%$ và nhóm Từ $18$ đến $60$ tuổi là $%s\\%%$. Hỏi kết luận thiên lệch của đoàn y tế đã đánh giá cao hơn tỉ lệ mắc bệnh thực tế của toàn phường bao nhiêu phần trăm?'''
            % (so_benh_gia_mau, p_gia, p_tre, p_trung)
        )

        loigiai = (
            '''Số người mắc bệnh thực tế ở từng nhóm tuổi của phường là:\\\\
- Nhóm Dưới $18$ tuổi: $1\\,000 \\cdot %s\\%% = %s$ (người).\\\\
- Nhóm Từ $18$ đến $60$ tuổi: $2\\,200 \\cdot %s\\%% = %s$ (người).\\\\
- Nhóm Trên $60$ tuổi: $800 \\cdot \\dfrac{%s}{200} = 800 \\cdot %s\\%% = %s$ (người).\\\\
Tổng số người mắc bệnh thực tế của toàn phường là:\\\\
$%s + %s + %s = %s$ (người).\\\\
Tỉ lệ mắc bệnh thực tế của toàn phường là:\\\\
$\\dfrac{%s}{4\\,000} \\cdot 100\\%% = %s\\%%$.\\\\
Mức độ đánh giá cao hơn thực tế của kết luận thiên lệch là:\\\\
$%s\\%% - %s\\%% = %s\\%%$.'''
            % (p_tre, benh_tre, p_trung, benh_trung, so_benh_gia_mau, p_gia, benh_gia,
               benh_tre, benh_trung, benh_gia, tong_benh, tong_benh, ti_le_thuc_str,
               p_gia, ti_le_thuc_str, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
