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

def bt_dang5_p4_b1_c5_ds7(self):
    # Dạng 5: Đánh giá tính đại diện của mẫu chọn theo quy luật số học (Bước nhảy chia hết)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        so_tang = random.choice([20, 25, 30])
        can_moi_tang = 10
        tong_can = so_tang * can_moi_tang
        duoi = random.choice(['01', '10'])
        vi_tri = 'căn góc đầu hành lang' if duoi == '01' else 'căn góc cuối hành lang'
        can_cuoi = f"{so_tang}{duoi}"

        noidungcauhoi = (
            '''Một tòa chung cư có $%s$ tầng, mỗi tầng có đúng $10$ căn hộ được đánh số liên tiếp từ $01$ đến $10$ ghép sau số tầng (ví dụ: tầng $1$ gồm các căn từ $101$ đến $110$, tầng $2$ gồm các căn từ $201$ đến $210$, ..., tầng $%s$ gồm các căn từ $%s01$ đến $%s10$).\\\\
Để khảo sát diện tích trung bình của các căn hộ trong tòa nhà, một nhóm khảo sát đã chọn tất cả các căn hộ có hai chữ số tận cùng là $%s$, tức là các căn hộ:
$$1%s;\\ 2%s;\\ 3%s;\\ \\dots;\\ %s.$$
Biết rằng ở mỗi tầng, căn hộ có hai chữ số tận cùng là $%s$ đều là %s có diện tích lớn nhất tầng.\\\\
a) Nhóm khảo sát đã lấy dữ liệu của bao nhiêu căn hộ trên tổng số bao nhiêu căn hộ của tòa nhà?\\\\
b) Cách chọn mẫu theo quy luật số học như trên có đảm bảo tính đại diện cho toàn bộ tòa nhà không? Vì sao?'''
            % (so_tang, so_tang, so_tang, so_tang, duoi, duoi, duoi, duoi, can_cuoi, duoi, vi_tri)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Tổng số căn hộ của toàn bộ tòa nhà là: $%s \\cdot 10 = %s$ (căn hộ).\\\\
Mỗi tầng có đúng $1$ căn hộ mang hai chữ số tận cùng là $%s$, nên nhóm khảo sát đã lấy dữ liệu của $%s$ căn hộ.
\\item Cách chọn mẫu này \\textbf{không đảm bảo tính đại diện} cho toàn bộ tòa nhà.\\\\
\\textit{Giải thích:} Mặc dù danh sách chọn trải đều từ tầng $1$ đến tầng $%s$, nhưng do bước nhảy bằng đúng số căn hộ trên một tầng ($10$ căn) nên tất cả các căn được chọn đều rơi vào đúng vị trí %s có diện tích lớn nhất tầng. Toàn bộ các căn hộ thường có diện tích nhỏ hơn đều bị bỏ sót, dẫn đến kết quả khảo sát diện tích trung bình bị sai lệch (cao hơn thực tế).
\\end{enumEX}'''
            % (so_tang, tong_can, duoi, so_tang, so_tang, vi_tri)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + '\n'
        '\\loigiai{\n' + str(loigiai) + '\n}\n'
        '\\end{ex}\n'
        '\\end{minipage}\n\n'
    )
    return content
