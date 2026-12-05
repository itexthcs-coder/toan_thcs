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

def bt_dang8_p4_b2_c2_ds7(self):
    # Dạng 8: Tìm chữ số thập phân thứ n sau dấu phẩy của một số thập phân vô hạn
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        n = random.randint(21, 65)
        chuoi_thap_phan = ''.join(str(i) for i in range(1, 50))
        chu_so_can_tim = chuoi_thap_phan[n - 1]
        
        so_chu_so_con_lai = n - 9
        thuong = so_chu_so_con_lai // 2
        du = so_chu_so_con_lai % 2
        
        if du == 0:
            so_thu = 10 + thuong - 1
            giai_thich_vi_tri = (
                'Vì $%s = 2 \\cdot %s$ (chia hết cho $2$) nên chữ số thập phân thứ $%s$ chính là chữ số hàng đơn vị (chữ số thứ hai) của số tự nhiên có hai chữ số thứ $%s$.\\\n'
                'Số tự nhiên có hai chữ số thứ $%s$ là: $10 + %s - 1 = %s$.\\\n'
                'Chữ số hàng đơn vị của số $%s$ là $%s$.' % (
                    so_chu_so_con_lai, thuong, n, thuong,
                    thuong, thuong, so_thu,
                    so_thu, chu_so_can_tim
                )
            )
        else:
            so_thu = 10 + thuong
            giai_thich_vi_tri = (
                'Vì $%s = 2 \\cdot %s + 1$ (chia $2$ dư $1$) nên chữ số thập phân thứ $%s$ chính là chữ số hàng chục (chữ số đầu tiên) của số tự nhiên có hai chữ số thứ $%s + 1 = %s$.\\\n'
                'Số tự nhiên có hai chữ số thứ $%s$ là: $10 + %s - 1 = %s$.\\\n'
                'Chữ số hàng chục của số $%s$ là $%s$.' % (
                    so_chu_so_con_lai, thuong, n, thuong, thuong + 1,
                    thuong + 1, thuong + 1, so_thu,
                    so_thu, chu_so_can_tim
                )
            )
            
        bang_minh_hoa = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            'Nhóm số & Các số thuộc nhóm & Số lượng số & Tổng số chữ số \\\\ \\hline\n'
            '$1$ chữ số & Từ $1$ đến $9$ & $9$ & $9 \\cdot 1 = 9$ \\\\ \\hline\n'
            '$2$ chữ số & Từ $10$ đến $99$ & $90$ & $90 \\cdot 2 = 180$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        )
            
        noidungcauhoi = ('''Cho số vô tỉ $x = 0,12345678910111213...$ được tạo thành bằng cách viết liên tiếp các số tự nhiên từ $1$ trở đi sau dấu phẩy. Hãy xác định chữ số thập phân thứ $%s$ sau dấu phẩy của số $x$.''' % n)
        
        loigiai = ('''Ta thống kê số lượng chữ số sau dấu phẩy theo từng nhóm số tự nhiên như bảng sau:%s\\
- Nhóm các số tự nhiên có $1$ chữ số (từ $1$ đến $9$) chiếm $9$ chữ số đầu tiên sau dấu phẩy.\\
- Số chữ số còn lại tính từ vị trí thứ $10$ đến vị trí thứ $%s$ là:
$$%s - 9 = %s \\text{ (chữ số)}$$
Mỗi số tự nhiên có $2$ chữ số (từ $10$ đến $99$) chiếm $2$ vị trí thập phân.\\
%s\\
Vậy chữ số thập phân thứ $%s$ sau dấu phẩy của số $x$ là $%s$.''' % (
            bang_minh_hoa,
            n, n, so_chu_so_con_lai,
            giai_thich_vi_tri,
            n, chu_so_can_tim
        ))
        
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
