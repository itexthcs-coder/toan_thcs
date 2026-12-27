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

def bt_dang1_p1_b2_c5_hh6(self):
    # Dạng 1: Khái niệm hình có tâm đối xứng và tâm đối xứng
    dang = random.choice(['dinh_nghia', 'ten_goi', 'goc_quay', 'chon_sai'])
    tam = random.choice(['O', 'I', 'M'])
    hinh = random.choice(['(H)', '(T)', '(K)'])

    if dang == 'dinh_nghia':
        da = 'Chồng khít với chính nó ở vị trí ban đầu trước khi quay'
        s = [
            'Lệch sang một góc $90^\\circ$ so với vị trí ban đầu',
            'Lớn gấp đôi hình ở vị trí ban đầu',
            'Chỉ trùng nhau tại đúng một điểm $%s$' % (tam),
            'Không thể đặt trùng lên vị trí ban đầu'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Hình $%s$ được gọi là hình có tâm đối xứng nếu có một điểm $%s$ sao cho khi quay hình đó xung quanh điểm $%s$ đúng một nửa vòng thì hình thu được:'
            % (hinh, tam, tam)
        )
        loigiai = (
            'Theo định nghĩa trong bài học, hình có tâm đối xứng là hình có điểm $%s$ sao cho khi quay hình đó xung quanh $%s$ đúng một nửa vòng thì hình thu được chồng khít với chính nó ở vị trí ban đầu.'
            % (tam, tam)
        )
    elif dang == 'ten_goi':
        da = 'Tâm đối xứng của hình $%s$' % (hinh)
        s = [
            'Trục đối xứng của hình $%s$' % (hinh),
            'Đỉnh đối xứng của hình $%s$' % (hinh),
            'Đường chéo chính của hình $%s$' % (hinh),
            'Trung điểm cạnh đáy của hình $%s$' % (hinh)
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Nếu khi quay hình $%s$ xung quanh điểm $%s$ đúng một nửa vòng mà hình thu được chồng khít với chính nó ở vị trí ban đầu thì điểm $%s$ được gọi là gì?'
            % (hinh, tam, tam)
        )
        loigiai = (
            'Điểm $%s$ được gọi là tâm đối xứng của hình $%s$.'
            % (tam, hinh)
        )
    elif dang == 'goc_quay':
        da = 'Quay đúng một nửa vòng ($180^\\circ$) xung quanh điểm $%s$' % (tam)
        s = [
            'Gấp đôi hình theo một đường thẳng đi qua $%s$' % (tam),
            'Quay đúng một phần tư vòng ($90^\\circ$) xung quanh điểm $%s$' % (tam),
            'Quay đúng một vòng trọn vẹn ($360^\\circ$) xung quanh điểm $%s$' % (tam),
            'Tịnh tiến hình theo hướng từ trái sang phải'
        ]
        das1, das2, das3 = random.sample(s, 3)
        noidungcauhoi = (
            'Để kiểm tra điểm $%s$ có phải là tâm đối xứng của một hình phẳng $%s$ hay không, ta thực hiện thao tác nào sau đây?'
            % (tam, hinh)
        )
        loigiai = (
            'Để kiểm tra điểm $%s$ có là tâm đối xứng của hình $%s$ không, ta quay hình xung quanh điểm $%s$ đúng một nửa vòng ($180^\\circ$) xem hình thu được có chồng khít với vị trí ban đầu hay không.'
            % (tam, hinh, tam)
        )
    else:
        da = 'Mọi hình phẳng quay một vòng trọn vẹn chồng khít với chính nó đều là hình có tâm đối xứng'
        s = [
            'Khi quay hình có tâm đối xứng một nửa vòng quanh tâm đối xứng $%s$, hình thu được chồng khít với chính nó ở vị trí ban đầu' % (tam),
            'Trong thực tế và hình học, có những hình có tâm đối xứng và cũng có những hình không có tâm đối xứng',
            'Điểm $%s$ giữ nguyên vị trí khi quay hình xung quanh chính điểm $%s$' % (tam, tam)
        ]
        das1, das2, das3 = s[0], s[1], s[2]
        noidungcauhoi = 'Phát biểu nào sau đây là SAI khi nói về hình có tâm đối xứng?'
        loigiai = (
            'Mọi hình bất kì khi quay trọn vẹn $1$ vòng ($360^\\circ$) đều trở về vị trí ban đầu; muốn là hình có tâm đối xứng thì phải chồng khít khi quay đúng một nửa vòng ($180^\\circ$). Do đó phát biểu đầu tiên là sai.'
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
